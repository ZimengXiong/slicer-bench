#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <string>
#include <vector>

constexpr double PI = 3.14159265358979323846;
constexpr double FILAMENT = PI * 0.875 * 0.875;
double LAYER = 0.2;
constexpr double PIXEL = 0.1;
constexpr int SIZE = 3520;
constexpr int WORDS = SIZE / 64;
constexpr double CORNER = 5;
constexpr double OUTER_SPEED = 120;
constexpr double DEFAULT_ACCEL = 5000;
constexpr double MAX_ACCEL = 20000;

enum Role { OUTER, INNER, OVERHANG, SOLID, SPARSE, GAP, SUPPORT, OTHER, TRAVEL, ROLES };
const char *NAMES[] = {"outer", "inner", "overhang", "solid", "sparse", "gap", "support", "other", "travel"};

struct Segment {
    float x0, y0, x1, y1, width;
    uint8_t role;
    int chain;
};

struct Move {
    double dx, dy, dz, length, speed, accel;
    double start = 0;
};

struct Weighted {
    std::vector<std::pair<float, float>> values;
    void add(double value, double weight) { values.emplace_back(value, weight); }
    double share(double low, double high) const {
        double total = 0, sum = 0;
        for (auto &v : values) {
            total += v.second;
            if (v.first >= low && v.first <= high) sum += v.second;
        }
        return total ? sum / total : 0;
    }
    double median() {
        if (values.empty()) return 0;
        std::sort(values.begin(), values.end());
        double total = 0, sum = 0;
        for (auto &v : values) total += v.second;
        for (auto &v : values)
            if ((sum += v.second) >= total / 2) return v.first;
        return values.back().first;
    }
};

struct Print {
    std::vector<std::vector<Segment>> layers;
    std::array<double, ROLES> filament{}, length{};
    std::array<Weighted, ROLES> width, speed, accel, upper;
    std::map<int, int> heights;
    long moves = 0, arcs = 0, travels = 0, retractions = 0;
    double seconds = 0, top = 0;
};

Role classify(const char *name) {
    std::string s(name);
    s.erase(s.find_last_not_of(" \r\n") + 1);
    for (auto &c : s) c = std::tolower(c);
    auto has = [&](const char *part) { return s.find(part) != std::string::npos; };
    if (has("support")) return SUPPORT;
    if (has("overhang")) return OVERHANG;
    if (has("bridge")) return SOLID;
    if (has("gap") || has("thin wall")) return GAP;
    if (has("outer") || has("external")) return OUTER;
    if (has("inner") || has("perimeter") || has("wall")) return INNER;
    if (has("skirt") || has("brim") || has("custom") || has("prime")) return OTHER;
    if (has("sparse") || s == "fill" || s == "infill" || s == "internal infill") return SPARSE;
    if (has("solid") || has("surface") || has("skin") || has("top") || has("bottom")) return SOLID;
    return OTHER;
}

double planned(std::vector<Move> &moves) {
    auto bound = [](const Move &m) { return 2 * m.accel * m.length; };
    for (size_t i = 1; i < moves.size(); ++i) {
        auto &a = moves[i - 1], &b = moves[i];
        double limit = 0;
        if (a.length > 0 && b.length > 0) {
            double cosine = -(a.dx * b.dx + a.dy * b.dy + a.dz * b.dz) / (a.length * b.length);
            if (cosine < 0.999999) {
                cosine = std::max(cosine, -0.999999);
                double sine = std::sqrt(0.5 * (1 - cosine));
                double radius = sine / (1 - sine);
                double tangent = sine / std::sqrt(0.5 * (1 + cosine));
                double corner = CORNER * CORNER * (std::sqrt(2.) - 1);
                limit = std::min({radius * corner, 0.5 * a.length * tangent * a.accel, 0.5 * b.length * tangent * b.accel,
                                  a.speed * a.speed, b.speed * b.speed});
            }
        }
        b.start = std::min(limit, a.start + bound(a));
    }
    double next = 0, total = 0;
    for (size_t i = moves.size(); i--;) {
        auto &m = moves[i];
        m.start = std::min(m.start, next + bound(m));
        double peak = std::min(m.speed * m.speed, 0.5 * (m.start + next) + m.accel * m.length);
        double cruise = std::sqrt(peak);
        double ramp = std::max(0., 2 * peak - m.start - next) / (2 * m.accel);
        total += (2 * cruise - std::sqrt(m.start) - std::sqrt(next)) / m.accel + std::max(0., m.length - ramp) / cruise;
        next = m.start;
    }
    moves.clear();
    return total;
}

Print load(const char *path) {
    Print print;
    auto file = std::fopen(path, "r");
    if (!file) std::exit(1);
    std::vector<Move> queue;
    char line[8192];
    double x = 0, y = 0, z = 0, e = 0, feed = 0, printing = DEFAULT_ACCEL, travelling = DEFAULT_ACCEL;
    bool relative = false, absolute = true, started = false;
    int chain = 0;
    bool labelled = false;
    Role role = OTHER;
    while (std::fgets(line, sizeof(line), file)) {
        if (*line == ';') {
            labelled |= !std::strncmp(line, ";TYPE:", 6) || !std::strncmp(line, "; FEATURE:", 10);
            if (!std::strncmp(line, ";TYPE:", 6)) role = classify(line + 6);
            else if (!std::strncmp(line, "; FEATURE:", 10)) role = classify(line + 10);
            else if (!std::strncmp(line, ";LAYER", 6) || !std::strncmp(line, "; CHANGE_LAYER", 14) ||
                     !std::strncmp(line, "; LAYER ", 8) || !std::strncmp(line, "; Change Object", 15)) started = true;
            continue;
        }
        if (auto *found = std::strstr(line, " ACCEL=")) printing = travelling = std::atof(found + 7);
        if (*line == 'M') {
            int code = std::atoi(line + 1);
            if (code == 82) relative = false;
            if (code == 83) relative = true;
            if (code == 204) {
                if (auto *p = std::strchr(line, 'S')) printing = travelling = std::atof(p + 1);
                if (auto *p = std::strchr(line, 'P')) printing = std::atof(p + 1);
                if (auto *p = std::strchr(line, 'T')) travelling = std::atof(p + 1);
            }
            continue;
        }
        if (*line != 'G') continue;
        char *p;
        int op = std::strtol(line + 1, &p, 10);
        if (op == 90) absolute = true;
        if (op == 91) absolute = false;
        if (op > 3 && op != 92) continue;
        double nx = x, ny = y, nz = z, delta = 0, i = 0, j = 0;
        while (*p && *p != ';') {
            char key = *p++;
            if (!std::strchr("XYZEFIJ", key)) continue;
            double value = std::strtod(p, &p);
            double base = absolute || op == 92 ? 0 : 1;
            if (key == 'X') nx = value + base * x;
            if (key == 'Y') ny = value + base * y;
            if (key == 'Z') nz = value + base * z;
            if (key == 'I') i = value;
            if (key == 'J') j = value;
            if (key == 'F') feed = value / 60;
            if (key == 'E') {
                if (op == 92) e = value;
                else {
                    delta = relative ? value : value - e;
                    e += delta;
                }
            }
        }
        if (!labelled) role = std::abs(feed - OUTER_SPEED) < 0.01 ? OUTER : OTHER;
        double dx = nx - x, dy = ny - y, dz = nz - z, flat = std::hypot(dx, dy);
        double sweep = 0, radius = 0, from = 0;
        if (op == 2 || op == 3) {
            radius = std::hypot(i, j);
            from = std::atan2(-j, -i);
            sweep = std::atan2(ny - y - j, nx - x - i) - from;
            if (op == 3 && sweep <= 0) sweep += 2 * PI;
            if (op == 2 && sweep >= 0) sweep -= 2 * PI;
            flat = radius * std::abs(sweep);
        }
        double length = std::hypot(flat, dz);
        double accel = std::clamp(delta > 0 ? printing : travelling, 1., MAX_ACCEL);
        if (op != 92 && started) {
            if (length < 1e-9 && delta != 0) {
                print.seconds += planned(queue);
                double push = std::abs(delta), speed = std::min(std::max(feed, 0.1), std::sqrt(push * 5000));
                print.seconds += push / speed + speed / 5000;
                if (delta < 0) ++print.retractions;
            } else if (length >= 1e-9) {
                int parts = sweep ? std::max(1, int(std::ceil(std::abs(sweep) / 0.1))) : 1;
                double px = x, py = y;
                for (int part = 1; part <= parts; ++part) {
                    double qx = nx, qy = ny;
                    if (sweep && part < parts) {
                        qx = x + i + radius * std::cos(from + sweep * part / parts);
                        qy = y + j + radius * std::sin(from + sweep * part / parts);
                    }
                    double qz = dz / parts;
                    queue.push_back({qx - px, qy - py, qz, std::sqrt((qx - px) * (qx - px) + (qy - py) * (qy - py) + qz * qz),
                                     std::max(feed, 0.1), accel});
                    if (delta > 0 && flat > 0) {
                        double area = delta * FILAMENT / flat;
                        double width = area / LAYER + LAYER * (1 - PI / 4);
                        size_t layer = std::max(0L, std::lround(nz / LAYER) - 1);
                        if (print.layers.size() <= layer) print.layers.resize(layer + 1);
                        print.layers[layer].push_back({float(px), float(py), float(qx), float(qy), float(width), uint8_t(role), chain});
                    }
                    px = qx;
                    py = qy;
                }
            }
            if (delta > 0 && flat > 0) {
                ++print.moves;
                print.arcs += sweep != 0;
                ++print.heights[std::lround(nz * 1000)];
                print.top = std::max(print.top, nz);
                print.filament[role] += delta * FILAMENT;
                print.length[role] += flat;
                print.width[role].add(delta * FILAMENT / flat / LAYER + LAYER * (1 - PI / 4), flat);
                print.speed[role].add(feed, flat);
                if (nz > 1.5 * LAYER) print.upper[role].add(feed, flat);
                print.accel[role].add(accel, flat);
            } else if (flat > 0) {
                ++chain;
                ++print.travels;
                print.length[TRAVEL] += flat;
                print.speed[TRAVEL].add(feed, flat);
                print.accel[TRAVEL].add(accel, flat);
            }
        }
        x = nx;
        y = ny;
        z = nz;
    }
    std::fclose(file);
    print.seconds += planned(queue);
    return print;
}

using Bitmap = std::vector<uint64_t>;

void span(Bitmap &map, int row, double from, double to, bool flip) {
    int a = std::max(0, int(std::ceil(from / PIXEL - 0.5))), b = std::min(SIZE - 1, int(std::ceil(to / PIXEL - 0.5)) - 1);
    for (int word = a / 64; a <= b && word <= b / 64; ++word) {
        uint64_t mask = ~0ull;
        if (word == a / 64) mask &= ~0ull << (a % 64);
        if (word == b / 64) mask &= ~0ull >> (63 - b % 64);
        auto &cell = map[size_t(row) * WORDS + word];
        cell = flip ? cell ^ mask : cell | mask;
    }
}

void bead(Bitmap &map, const Segment &s) {
    double r = s.width / 2, dx = s.x1 - s.x0, dy = s.y1 - s.y0, length = std::hypot(dx, dy);
    int low = std::max(0, int((std::min(s.y0, s.y1) - r) / PIXEL)), high = std::min(SIZE - 1, int((std::max(s.y0, s.y1) + r) / PIXEL) + 1);
    for (int row = low; row <= high; ++row) {
        double y = (row + 0.5) * PIXEL, from = 1e9, to = -1e9;
        for (auto [cx, cy] : {std::pair<double, double>{s.x0, s.y0}, {s.x1, s.y1}}) {
            double h = r * r - (y - cy) * (y - cy);
            if (h <= 0) continue;
            from = std::min(from, cx - std::sqrt(h));
            to = std::max(to, cx + std::sqrt(h));
        }
        if (length > 1e-9) {
            double nx = -dy / length * r, ny = dx / length * r;
            double px[] = {s.x0 + nx, s.x1 + nx, s.x1 - nx, s.x0 - nx}, py[] = {s.y0 + ny, s.y1 + ny, s.y1 - ny, s.y0 - ny};
            for (int k = 0; k < 4; ++k) {
                int n = (k + 1) % 4;
                if ((py[k] <= y) == (py[n] <= y)) continue;
                double at = px[k] + (y - py[k]) / (py[n] - py[k]) * (px[n] - px[k]);
                from = std::min(from, at);
                to = std::max(to, at);
            }
        }
        if (from < to) span(map, row, from, to, false);
    }
}

void outline(Bitmap &map, const std::vector<std::array<double, 2>> &loop) {
    std::vector<std::vector<double>> rows(SIZE);
    for (size_t k = 0; k < loop.size(); ++k) {
        auto a = loop[k], b = loop[(k + 1) % loop.size()];
        if (a[1] > b[1]) std::swap(a, b);
        int low = std::max(0, int(std::ceil(a[1] / PIXEL - 0.5))), high = std::min(SIZE - 1, int(std::ceil(b[1] / PIXEL - 0.5)) - 1);
        for (int row = low; row <= high; ++row)
            rows[row].push_back(a[0] + ((row + 0.5) * PIXEL - a[1]) / (b[1] - a[1]) * (b[0] - a[0]));
    }
    for (int row = 0; row < SIZE; ++row) {
        std::sort(rows[row].begin(), rows[row].end());
        for (size_t k = 0; k + 1 < rows[row].size(); k += 2) span(map, row, rows[row][k], rows[row][k + 1], true);
    }
}

struct Maps {
    Bitmap slice = Bitmap(size_t(SIZE) * WORDS), shell = Bitmap(size_t(SIZE) * WORDS);
};

Maps draw(const Print &print, size_t layer) {
    Maps maps;
    if (layer >= print.layers.size()) return maps;
    auto &segments = print.layers[layer];
    for (size_t from = 0, to; from < segments.size(); from = to) {
        bool wall = true, outer = false;
        for (to = from; to < segments.size() && segments[to].chain == segments[from].chain; ++to) {
            outer |= segments[to].role == OUTER;
            wall &= segments[to].role == OUTER || segments[to].role == OVERHANG;
            if (segments[to].role != SPARSE && segments[to].role != SUPPORT && segments[to].role != OTHER) bead(maps.shell, segments[to]);
        }
        auto &first = segments[from], &last = segments[to - 1];
        if (!wall || !outer || to - from < 3 || std::hypot(first.x0 - last.x1, first.y0 - last.y1) > 1) continue;
        std::vector<std::array<double, 2>> loop;
        for (size_t k = from; k < to; ++k) loop.push_back({segments[k].x0, segments[k].y0});
        loop.push_back({last.x1, last.y1});
        outline(maps.slice, loop);
    }
    return maps;
}

struct Overlap {
    long both = 0, either = 0;
    double worst = 1;
    void add(const Bitmap &a, const Bitmap &b) {
        long common = 0, all = 0;
        for (size_t k = 0; k < a.size(); ++k) {
            common += __builtin_popcountll(a[k] & b[k]);
            all += __builtin_popcountll(a[k] | b[k]);
        }
        both += common;
        either += all;
        if (all) worst = std::min(worst, double(common) / all);
    }
    double iou() const { return either ? double(both) / either : 0; }
};

int main(int argc, char **argv) {
    LAYER = std::atof(argv[1]);
    ++argv;
    --argc;
    std::vector<Print> prints;
    for (int k = 1; k < argc; ++k) prints.push_back(load(argv[k]));
    auto &own = prints[0];
    size_t count = 0;
    for (auto &p : prints) count = std::max(count, p.layers.size());
    std::vector<Overlap> slices(argc - 2), shells(argc - 2);
    for (size_t layer = 0; argc > 2 && layer < count; ++layer) {
        auto mine = draw(own, layer);
        for (int k = 2; k < argc; ++k) {
            auto other = draw(prints[k - 1], layer);
            slices[k - 2].add(mine.slice, other.slice);
            shells[k - 2].add(mine.shell, other.shell);
        }
    }
    double filament = 0;
    for (int role = 0; role < ROLES; ++role)
        if (role != SUPPORT) filament += own.filament[role];
    std::printf("{\"layers\": %zu, \"max_z\": %.3f, \"filament_mm3\": %.2f, \"moves\": %ld, \"arcs\": %ld, \"travels\": %ld, "
                "\"retractions\": %ld, \"seconds\": %.0f, \"roles\": {",
                own.heights.size(), own.top, filament, own.moves, own.arcs, own.travels, own.retractions, own.seconds);
    const char *comma = "";
    for (int role = 0; role < ROLES; ++role) {
        if (!own.length[role]) continue;
        std::printf("%s\"%s\": {\"mm3\": %.1f, \"mm\": %.0f, \"width\": %.4f, \"speed\": %.1f, \"accel\": %.0f, \"at_120\": %.4f, \"at_200\": %.4f}", comma, NAMES[role],
                    own.filament[role], own.length[role], own.width[role].median(), own.speed[role].median(), own.accel[role].median(),
                    own.upper[role].share(116.4, 123.6), own.upper[role].share(194, 206));
        comma = ", ";
    }
    std::printf("}, \"overlap\": [");
    for (int k = 2; k < argc; ++k)
        std::printf("%s{\"slice\": %.5f, \"worst_layer\": %.5f, \"shell\": %.5f}", k > 2 ? ", " : "", slices[k - 2].iou(),
                    slices[k - 2].worst, shells[k - 2].iou());
    std::printf("]}\n");
}
