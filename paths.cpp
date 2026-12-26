#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <set>
#include <string>
#include <vector>

using namespace std;
using Span = pair<int, int>;
using Raster = map<int, vector<Span>>;
constexpr double pi = 3.141592653589793;
constexpr double filament = pi * .875 * .875;
constexpr double pixel = .1;
enum Role { Outer, Inner, Sparse, Support, Travel, Other, Count };
const char *names[] = {"outer",   "inner",  "sparse",
                       "support", "travel", "other"};

Role classify(string name) {
  for (char &c : name)
    c = tolower(static_cast<unsigned char>(c));
  auto has = [&](const char *s) { return name.find(s) != string::npos; };
  if (has("support"))
    return Support;
  if (has("outer") || has("external perimeter"))
    return Outer;
  if (has("inner") || has("perimeter"))
    return Inner;
  if (has("sparse") || has("internal infill") || name.substr(0, 4) == "fill")
    return Sparse;
  return Other;
}

struct Histogram {
  map<int, double> weights;
  double total = 0;
  void add(double v, double distance) {
    weights[lround(v * 10000)] += distance;
    total += distance;
  }
  double median() const {
    double sum = 0;
    for (auto [v, w] : weights)
      if ((sum += w) >= total / 2)
        return v * .0001;
    return 0;
  }
  double fraction(double speed) const {
    double sum = 0;
    for (auto [v, w] : weights)
      if (abs(v * .0001 - speed) <= .03 * speed)
        sum += w;
    return total ? sum / total : 0;
  }
};

struct Stats {
  double volume = 0;
  Histogram width, speed, accel;
};

struct Part {
  double x1, y1, x2, y2, height, top = 0;
};

struct Slice {
  Raster mask;
  array<Stats, Count> stats;
  set<int> levels;
  vector<Part> parts;
  double top = 0, volume = 0;
  long arcs = 0, moves = 0, outside = 0, invalid = 0;
};

void stroke(Raster &mask, int layer, double x, double y, double u, double v) {
  constexpr double r = .21;
  double dx = u - x, dy = v - y, len = hypot(dx, dy);
  if (len < 1e-9)
    return;
  int first = ceil((min(y, v) - r) / pixel - .5),
      last = floor((max(y, v) + r) / pixel - .5);
  for (int row = first; row <= last; ++row) {
    double z = (row + .5) * pixel, lo = 1e6, hi = -1e6;
    for (auto [a, b] : {pair{x, y}, pair{u, v}}) {
      double d = r * r - (z - b) * (z - b);
      if (d >= 0) {
        lo = min(lo, a - sqrt(d));
        hi = max(hi, a + sqrt(d));
      }
    }
    if (abs(dy) > 1e-10) {
      for (double s : {-r, r}) {
        double t = (z - y - s * dx / len) / dy;
        if (t < 0 || t > 1)
          continue;
        double a = x + t * dx - s * dy / len;
        lo = min(lo, a);
        hi = max(hi, a);
      }
    }
    if (hi > lo)
      mask[layer * 4096 + row].emplace_back(ceil(lo / pixel - .5),
                                            ceil(hi / pixel - .5));
  }
}

long long merge_rows(Raster &mask) {
  long long area = 0;
  for (auto &[key, row] : mask) {
    sort(row.begin(), row.end());
    size_t n = 0;
    for (auto [a, b] : row) {
      if (n && row[n - 1].second >= a)
        row[n - 1].second = max(row[n - 1].second, b);
      else
        row[n++] = {a, b};
    }
    row.resize(n);
    for (auto [a, b] : row)
      area += b - a;
  }
  return area;
}

long long intersection(const Raster &a, const Raster &b) {
  long long count = 0;
  for (auto &[key, row] : a) {
    auto it = b.find(key);
    if (it == b.end())
      continue;
    auto &other = it->second;
    size_t j = 0;
    for (auto [x, y] : row) {
      while (j < other.size() && other[j].second <= x)
        ++j;
      for (size_t i = j; i < other.size() && other[i].first < y; ++i)
        count += max(0, min(y, other[i].second) - max(x, other[i].first));
    }
  }
  return count;
}

Slice parse(const char *path, double layer, vector<Part> parts) {
  Slice out;
  out.parts = parts;
  FILE *f = fopen(path, "rb");
  if (!f)
    exit(2);
  char line[32768];
  double x = 0, y = 0, z = 0, e = 0, speed = 0, print = 0, travel = 0;
  bool relative = false, absolute = true;
  Role role = Other;
  while (fgets(line, sizeof(line), f)) {
    if (!strncmp(line, ";TYPE:", 6))
      role = classify(line + 6);
    if (!strncmp(line, "; FEATURE:", 10))
      role = classify(line + 10);
    if (*line == ';')
      continue;
    if (auto p = strchr(line, ';'))
      *p = 0;
    if (auto p = strstr(line, " ACCEL="))
      print = travel = atof(p + 7);
    if (*line == 'M') {
      int code = atoi(line + 1);
      if (code == 82)
        relative = false;
      if (code == 83)
        relative = true;
      if (code == 204) {
        if (auto p = strchr(line, 'S'))
          print = travel = atof(p + 1);
        if (auto p = strchr(line, 'P'))
          print = atof(p + 1);
        if (auto p = strchr(line, 'T'))
          travel = atof(p + 1);
      }
    }
    if (*line != 'G')
      continue;
    char *p;
    int op = strtol(line + 1, &p, 10);
    if (op == 90)
      absolute = true;
    if (op == 91)
      absolute = false;
    bool arc = op == 2 || op == 3;
    if (!arc && op != 0 && op != 1 && op != 92)
      continue;
    double u = x, v = y, w = z, de = 0, i = 0, j = 0;
    while (*p) {
      char k = *p++;
      if (!strchr("XYZEFIJ", k))
        continue;
      char *start = p;
      double val = strtod(p, &p);
      if (start == p || !isfinite(val) || abs(val) > 1e7) {
        ++out.invalid;
        break;
      }
      bool abspos = absolute || op == 92;
      if (k == 'X')
        u = val + (abspos ? 0 : x);
      if (k == 'Y')
        v = val + (abspos ? 0 : y);
      if (k == 'Z')
        w = val + (abspos ? 0 : z);
      if (k == 'I')
        i = val;
      if (k == 'J')
        j = val;
      if (k == 'F')
        speed = val / 60;
      if (k == 'E') {
        if (op == 92)
          e = val;
        else {
          de = relative ? val : val - e;
          e += de;
        }
      }
    }
    double d = hypot(x - u, y - v);
    double angle = 0, sweep = 0, r = hypot(i, j);
    if (arc) {
      ++out.arcs;
      if (r <= 0 || abs(r - hypot(u - x - i, v - y - j)) > .1) {
        ++out.invalid;
        continue;
      }
      angle = atan2(-j, -i);
      sweep = atan2(v - y - j, u - x - i) - angle;
      if (op == 2 && sweep >= 0)
        sweep -= 2 * pi;
      if (op == 3 && sweep <= 0)
        sweep += 2 * pi;
      d = r * abs(sweep);
    }
    if (op != 92 && d > 1e-7) {
      auto &s = out.stats[de > 0 ? role : Travel];
      if (w > layer * 1.5) {
        s.speed.add(speed, d);
        s.accel.add(de > 0 ? print : travel, d);
      }
      if (de > 0) {
        if (min({u, v, x, y}) < -.01 || max({u, v, x, y, w}) > 350.01 ||
            w <= 0 || speed <= 0) {
          ++out.invalid;
          break;
        }
        ++out.moves;
        s.volume += de * filament;
        s.width.add(de * filament / d / layer + layer * (1 - pi / 4), d);
        if (role != Support) {
          out.volume += de * filament;
          out.top = max(out.top, w);
          out.levels.insert(lround(w * 1000));
          bool found = false;
          for (auto &b : out.parts)
            if (u >= b.x1 - .5 && u <= b.x2 + .5 && v >= b.y1 - .5 &&
                v <= b.y2 + .5) {
              b.top = max(w, b.top);
              found = true;
              break;
            }
          if (!found)
            ++out.outside;
          if (role == Outer) {
            int steps = arc ? max(1, int(ceil(d / .1))) : 1;
            double a = x, b = y;
            for (int t = 1; t <= steps; ++t) {
              double c =
                  t == steps ? u : x + i + r * cos(angle + sweep * t / steps);
              double h =
                  t == steps ? v : y + j + r * sin(angle + sweep * t / steps);
              stroke(out.mask, lround(w / layer), a, b, c, h);
              a = c;
              b = h;
            }
          }
        }
      }
    }
    x = u;
    y = v;
    z = w;
  }
  if (ferror(f))
    ++out.invalid;
  fclose(f);
  return out;
}

int main(int argc, char **argv) {
  double layer = atof(argv[1]);
  vector<Part> parts;
  Part p;
  while (scanf("%lf%lf%lf%lf%lf", &p.x1, &p.y1, &p.x2, &p.y2, &p.height) == 5)
    parts.push_back(p);
  Raster base;
  long long reference = 0;
  for (int k = 2; k < argc; ++k) {
    auto s = parse(argv[k], layer, parts);
    long long area = merge_rows(s.mask);
    if (k == 2) {
      base = move(s.mask);
      reference = area;
    }
    long long both = k == 2 ? area : intersection(base, s.mask);
    double iou = double(both) / max(1LL, reference + area - both);
    printf("{\"iou\":%.7f,\"layers\":%zu,\"z\":%.4f,\"filament_mm3\":%.4f,"
           "\"moves\":%ld,\"invalid\":%ld,\"outside\":%ld,\"support_mm3\":%.4f",
           iou, s.levels.size(), s.top, s.volume, s.moves, s.invalid, s.outside,
           s.stats[Support].volume);
    printf(",\"arcs\":%ld", s.arcs);
    int hit = 0;
    for (auto b : s.parts)
      if (b.top > 0 && abs(b.top - b.height) <= layer * 1.1)
        ++hit;
    printf(",\"parts\":%d", hit);
    for (int i = 0; i < Count; i++) {
      auto &r = s.stats[i];
      printf(",\"%s_width\":%.4f,\"%s_speed\":%.2f,\"%s_accel\":%.1f,\"%s_"
             "target_share\":%.4f,\"%s_mm\":%.2f",
             names[i], r.width.median(), names[i], r.speed.median(), names[i],
             r.accel.median(), names[i],
             r.speed.fraction(i == Outer    ? 120
                              : i == Travel ? 350
                                            : 200),
             names[i], r.speed.total);
    }
    puts("}");
  }
}
