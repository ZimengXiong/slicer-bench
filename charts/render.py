import csv
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import geometric_mean, median

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as MPath
from PIL import Image

OUT = Path(__file__).resolve().parent
DATA = OUT.parent / 'results'
ALPACA = OUT / 'logos/alpaca.png'
W, H, DPI = 2160, 2700, 300
INK, SOFT = '#111111', '#666666'
NEW, OLD, OTHER = '#4B1F86', '#8B66C4', '#D6D6D6'
SYSTEMS = {'ubuntu-24.04': 'Linux', 'macos-15': 'macOS', 'windows-latest': 'Windows'}
NAMES = {'CuraEngine': 'Cura\n5.14.1', 'OrcaSlicer': 'Orca\n2.5.4', 'PrusaSlicer': 'Prusa\n2.9.8',
         'SuperSlicer': 'Super\n2.5.59.13', 'Bambu Studio': 'Bambu\n02.09.02.65', 'Mica': 'Mica\nff33da4',
         'MacSlice': 'MacSlice\n6185076', 'Gladius': 'Gladius\n0.3.0a, no gyroid'}
LANGUAGES = {'Pancake': 'C++', 'Cura': 'C++', 'Orca': 'C++', 'Prusa': 'C++', 'Super': 'C++', 'Bambu': 'C++',
             'Gladius': 'Rust', 'Mica': 'Rust', 'MacSlice': 'Swift'}
DEV, LOW, PREV, OLD_STABLE = 'Pancake\n0.6.2-dev', 'Pancake\n0.6.2-dev low-mem', 'Pancake\n0.6.1-dev', 'Pancake\n0.5.15'
RIVALS = [NAMES['OrcaSlicer'], NAMES['Bambu Studio'], NAMES['PrusaSlicer'], NAMES['CuraEngine']]
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Inter', 'Nimbus Sans', 'Liberation Sans']})


class Canvas:
    def __init__(self):
        self.fig = plt.figure(figsize=(W / DPI, H / DPI), dpi=DPI, facecolor='#ffffff')
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set(xlim=(0, W), ylim=(H, 0))
        self.ax.axis('off')
        self.boxes, self.bars = [], []

    def text(self, x, y, s, px, color=INK, ha='left', weight='normal', track=True):
        t = self.ax.text(x, y + 0.364 * px, s, fontsize=px * 72 / DPI, color=color, ha=ha, va='baseline', weight=weight)
        b = t.get_window_extent(self.fig.canvas.get_renderer())
        box = (b.x0, y - 0.37 * px, b.x1, y + 0.37 * px)
        if track:
            self.boxes.append((s, box))
        return box

    def image(self, path, cx, cy, size):
        im = Image.open(path).convert('RGBA')
        a = np.asarray(im).astype(int)
        ys, xs = np.where((a[..., 3] > 40) & (a[..., :3].min(axis=2) < 246))
        im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
        k = size / max(im.size)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.Resampling.LANCZOS)
        x0, y0 = round(cx - im.width / 2), round(cy - im.height / 2)
        self.ax.imshow(np.asarray(im), extent=(x0, x0 + im.width, y0 + im.height, y0), interpolation='nearest', zorder=3)
        self.ax.set(xlim=(0, W), ylim=(H, 0))

    def bar(self, x, y, w, h, color):
        self.ax.add_patch(Rectangle((x, y - h / 2), w, h, facecolor=color, linewidth=0))
        self.bars.append((f'bar at {y:.0f}', (x, y - h / 2, x + w, y + h / 2)))

    def whisker(self, lo, hi, y, cap, color):
        for xs, ys in (((lo, hi), (y, y)), ((lo, lo), (y - cap, y + cap)), ((hi, hi), (y - cap, y + cap))):
            self.ax.plot(xs, ys, color=color, linewidth=4.5 * 72 / DPI, solid_capstyle='butt', zorder=4)

    def brace(self, x, y, half):
        self.ax.add_patch(PathPatch(MPath([(x - 16, y - half), (x, y - half), (x, y + half), (x - 16, y + half)]), facecolor='none',
                                    edgecolor='#A6A6A6', linewidth=5 * 72 / DPI, capstyle='butt', joinstyle='miter'))

    def hits(self, pts, m):
        x, y = pts.T
        return [s for s, (x0, y0, x1, y1) in self.boxes + self.bars if ((x > x0 - m) & (x < x1 + m) & (y > y0 - m) & (y < y1 + m)).any()]

    def connect(self, a, b, width=15, head=46, spread=38):
        a, b = np.array(a, float), np.array(b, float)
        t = np.linspace(0, 1, 400)[:, None]
        for bulge in range(150, 900, 5):
            far = max(a[0], b[0]) + bulge
            c1, c2 = (far, a[1]), (far, b[1])
            pts = (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * np.array(c1) + 3 * (1 - t) * t ** 2 * np.array(c2) + t ** 3 * b
            if not self.hits(pts, 32):
                break
        assert not self.hits(pts, 14) and pts[:, 0].max() < W - 80
        style = dict(facecolor='none', edgecolor=NEW, linewidth=width * 72 / DPI, capstyle='round', joinstyle='round', zorder=6)
        self.ax.add_patch(PathPatch(MPath([a, c1, c2, b], [1, 4, 4, 4]), **style))
        back = pts[np.argmin(abs(np.hypot(*(pts - b).T) - head))] - b
        ang = math.atan2(back[1], back[0])
        tips = [b + head * np.array((math.cos(ang + s), math.sin(ang + s))) for s in (math.radians(spread), -math.radians(spread))]
        self.ax.add_patch(PathPatch(MPath([tips[0], b, tips[1]], [1, 2, 2]), **style))

    def title(self, title, *lines):
        self.text(90, 132, title, 118, weight='medium')
        for i, line in enumerate(lines):
            self.text(92, 246 + 72 * i, line, 56, SOFT)

    def label(self, y, name, px=68, size=108):
        lines = name.split('\n')
        self.image(OUT / 'logos' / f'{lines[0].split()[0].lower()}.png', 90 + size / 2, y, size)
        x = 90 + size + 34
        name_box = self.text(x, y - px * 0.56, lines[0], px)
        self.text(name_box[2] + 18, y - px * 0.56 + 0.364 * (px - 38), LANGUAGES[lines[0]], 38, SOFT)
        self.text(x, y + px * 0.56, lines[1], px * 0.86, SOFT)

    def save(self, name, note):
        self.text(92, H - 66, note, 31, SOFT)
        t = self.text(W - 90, H - 66, 'Alpaca Engineering', 40, SOFT, 'right')
        self.image(ALPACA, t[0] - 40, H - 68, 54)
        for i, (s, a) in enumerate(self.boxes):
            assert a[0] >= 60 and a[2] <= W - 60, (name, 'outside', s, a)
            for q, b in self.boxes[i + 1:] + [(n, (x0 - 14, y0, x1, y1)) for n, (x0, y0, x1, y1) in self.bars if a[0] < x0]:
                assert not (a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]), (name, 'overlap', s, q)
        self.fig.savefig(OUT / name, dpi=DPI)
        plt.close(self.fig)


def tone(n):
    return NEW if '0.6.2' in n else OLD if 'Pancake' in n else OTHER


def ranked(val, names, keys):
    return sorted(names, key=lambda n: val.get((n, 'Linux')) or geometric_mean(val[n, s] for s in keys if (n, s) in val))


def grouped(c, order, keys, val, fmt, top, bottom, extra=None, span=None, hops=(), bh=66, x0=822, room=985, least=132, name=True, px=68, logo=108):
    shown = {n: [s for s in keys if (n, s) in val] for n in order}
    tall = {n: len(shown[n]) * bh + (len(shown[n]) - 1) * 5 for n in order}
    gap = (bottom - top - sum(max(t, least) for t in tall.values())) / (len(order) - 1)
    assert gap >= 14, gap
    k = room / max(max(v, span[key][1] if span else 0) for key, v in val.items() if key[0] in order)
    ends, edge = {}, top
    for n in order:
        yc = edge + max(tall[n], least) / 2
        edge += max(tall[n], least) + gap
        c.label(yc, n, px, logo)
        inside = all(val[n, s] * k > c.width[s] + 36 for s in shown[n])
        right = 0
        for j, s in enumerate(shown[n]):
            v, y, col = val[n, s], yc + (j - (len(shown[n]) - 1) / 2) * (bh + 5), tone(n)
            c.bar(x0, y, v * k, bh, col)
            end = x0 + v * k
            if span and span[n, s][1] - span[n, s][0] > 0.01:
                lo, hi = (x0 + q * k for q in span[n, s])
                c.whisker(lo, hi, y, bh * 0.26, {NEW: '#A98BD8', OLD: '#3B1E66', OTHER: '#555555'}[col])
                end = max(end, hi)
            if inside:
                c.text(x0 + 18, y, s if name else '', 46, INK if col == OTHER else 'white', track=False)
            else:
                end = c.text(end + 16, y, s, 46)[2]
            end = c.text(end + 18, y, fmt(v), 58)[2]
            if extra:
                end = c.text(end + 22, y, extra(n, s), 46, SOFT)[2]
            right = max(right, end)
        if n in hops:
            c.brace(right + 34, yc, tall[n] / 2)
            ends[n] = right + 56, yc
    for i, (a, b) in enumerate(zip(hops, hops[1:])):
        c.connect((ends[a][0], ends[a][1] - 34 * (i > 0)), (ends[b][0], ends[b][1] + 34 * (i + 2 < len(hops))))


def canvas(keys):
    c = Canvas()
    c.width = {}
    for s in keys:
        b = c.text(0, 0, s, 46, track=False)
        c.width[s] = b[2] - b[0]
        c.ax.texts[-1].remove()
    return c


def short(slicer, version):
    if slicer == 'PancakeSlicer':
        return LOW if 'low' in version else f'Pancake\n{version}'
    assert version in NAMES[slicer], (slicer, version)
    return NAMES[slicer]


def load(name, field):
    rows = [r for r in csv.DictReader(open(DATA / f'{name}.csv'))]
    assert rows and all(r['valid'] == 'True' and r['parity'] == 'ok' for r in rows)
    out = {k: defaultdict(list) for k in ('ratio', 'wall', 'peak')}
    for r in rows:
        key = short(r['slicer'], r['version']), field(r), r['plate']
        out['ratio'][key].append(float(r['ratio']))
        out['wall'][key].append(float(r['wall_s']))
        out['peak'][key].append(int(r['peak_rss_kib']) / 1024)
    return out


def merge(data, groups):
    speed, secs, span = {}, {}, {}
    for n in {k[0] for k in data['ratio']}:
        for label, cells in groups.items():
            found = [(n, *c) for c in cells if (n, *c) in data['ratio']]
            if not found:
                continue
            assert len(found) == len(cells), (n, label)
            speed[n, label] = geometric_mean(median(data['ratio'][k]) for k in found)
            secs[n, label] = geometric_mean(median(data['wall'][k]) for k in found)
            span[n, label] = tuple(geometric_mean(np.percentile(data['ratio'][k], q) for k in found) for q in (25, 75))
    return speed, secs, span


def show(name, order, keys, val, digits):
    print(name)
    for n in order:
        print('  ', n.replace('\n', ' '), {s: round(val[n, s], digits) for s in keys if (n, s) in val})


def times(v):
    return f'{v:.2f}×'


def mib(v):
    return f'{v:,.0f} MiB'


def seconds(secs):
    return lambda n, s: f'{secs[n, s]:.1f} s'


oses = list(SYSTEMS.values())
EIGHT = [DEV, LOW, OLD_STABLE, *RIVALS]
ALL = [*EIGHT, NAMES['SuperSlicer'], NAMES['Mica'], NAMES['Gladius'], NAMES['MacSlice']]
HOPS = [OLD_STABLE, DEV]
voron = load('speed-mem-bench', lambda r: SYSTEMS[r['os']])
single = load('single-part-bench', lambda r: 'Linux')
xl = load('xl-stress-bench', lambda r: 'Linux')
cases = load('situations-bench', lambda r: 'Linux')

speed, secs, span = merge(voron, {s: [(s, str(p)) for p in range(1, 10)] for s in oses})
order = ranked(speed, ALL, oses)
show('speed', order, oses, speed, 3)
show('speed seconds', order, oses, secs, 2)
c = canvas(oses)
c.title('Voron 2.4 slicing time', '155 parts on 9 plates, GitHub runners, Pancake 0.6.2-dev = 1×', 'Seconds are the geometric mean per plate, whiskers Q1–Q3')
c.image(OUT / 'logos' / 'voron24.jpg', 1935, 195, 290)
grouped(c, order, oses, speed, times, 392, 2556, seconds(secs), span, HOPS, bh=54, room=890, least=128)
c.save('plates-speed.png', 'Methodology: github.com/ZimengXiong/slicer-bench  run 51890844715 @ 151c9bb')

memory = {(n, s): median(v) for (n, s, p), v in voron['peak'].items() if p == '7'}
order = ranked(memory, ALL, oses)
show('memory', order, oses, memory, 0)
c = canvas(oses)
c.title('Voron 2.4 peak memory', 'Plate 7 with 28 parts, median of 4 or 5 GitHub runners')
c.image(OUT / 'logos' / 'voron24.jpg', 1935, 195, 290)
grouped(c, order, oses, memory, mib, 330, 2556, hops=HOPS, bh=56, room=960, least=128)
c.save('plates-memory.png', 'Methodology: github.com/ZimengXiong/slicer-bench  run 51890844715 @ 151c9bb')

SMALL = ['benchy', 'pi4_case', 'mini_z_bottom', 'gridfinity_5x3', 'nema23_gearbox']
mixed = {k: single[k] | xl[k] for k in single}
groups = {'5 small parts': SMALL, 'Moon crater': ['moon_tycho'], '53-part XL plate': ['xl_plate'], '4× 3DBenchy': ['xl_benchy']}
keys = list(groups)
speed, secs, span = merge(mixed, {k: [('Linux', p) for p in v] for k, v in groups.items()})
order = ranked(speed, EIGHT, keys)
show('single', order, keys, speed, 3)
show('single seconds', order, keys, secs, 2)
c = canvas(keys)
c.title('Single parts and XL prints', 'Linux GitHub runners, Pancake 0.6.2-dev = 1×, whiskers Q1–Q3', 'Seconds are per slice, geometric mean for the 5 small parts')
grouped(c, order, keys, speed, times, 392, 2556, seconds(secs), span, bh=58, room=610)
c.save('single-parts-and-xl.png', 'Methodology: github.com/ZimengXiong/slicer-bench  runs 51887906147, 51887904228 @ 5841b9d')

names = {'0.12 mm layers': 'fine_moon', 'Tree supports': 'tree_arm', '4 walls, 40%': 'functional_gearbox', 'Arachne walls': 'arachne_gridfinity', 'Classic walls': 'classic_gridfinity'}
keys = list(names)
speed, secs, span = merge(cases, {k: [('Linux', p)] for k, p in names.items()})
order = ranked(speed, EIGHT, keys)
show('situations', order, keys, speed, 3)
show('situations seconds', order, keys, secs, 2)
c = canvas(keys)
c.title('Everyday print settings', 'Linux GitHub runners, Pancake 0.6.2-dev = 1×, whiskers Q1–Q3', 'Seconds are per slice, Cura has no classic walls')
grouped(c, order, keys, speed, times, 392, 2556, seconds(secs), span, bh=48, room=600)
c.save('situations.png', 'Methodology: github.com/ZimengXiong/slicer-bench  run 51887902005 @ 5841b9d')
