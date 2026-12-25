import re
import sys
from collections import defaultdict
from pathlib import Path
def load(f):
    raw = f.read_bytes().replace(b'\r\n', b'\n').decode(errors='replace')
    st = dict(lines=raw.count('\n'), cmds=0, ext=0, travel=0, arcs=0, retract=0, layers=0)
    x = y = z = e = 0.0; rel = False; started = False; role = ''
    layers = []; roles = defaultdict(float); body = []
    length = 0.0; cur = [0.0, 0]
    for line in raw.split('\n'):
        if line.startswith((';LAYER_CHANGE', '; CHANGE_LAYER')):
            started = True; cur = [0.0, 0, set()]; layers.append(cur); continue
        if line.startswith((';TYPE:', '; FEATURE:')): role = line.split(':', 1)[1].strip(); continue
        c = line.split(';')[0].rstrip()
        if not c: continue
        st['cmds'] += 1; body.append(c)
        if c == 'M82': rel = False
        elif c == 'M83': rel = True
        if not re.match(r'G(0|1|2|3|92)\b', c): continue
        w = {t[0]: t[1:] for t in c.split()[1:] if len(t) > 1}
        op = c.split()[0]
        try: v = {k: float(a) for k, a in w.items() if k in 'XYZEF'}
        except ValueError: continue
        if op == 'G92':
            if 'E' in v: e = v['E']
            continue
        px, py = x, y
        x, y, z = v.get('X', x), v.get('Y', y), v.get('Z', z)
        d = 0.0
        if 'E' in v:
            d = v['E'] if rel else v['E'] - e
            e = e + d if rel else v['E']
        mv = 'X' in v or 'Y' in v
        if not started: continue
        if mv and d > 0:
            st['ext'] += 1; st['arcs'] += op in ('G2', 'G3'); length += d
            cur[0] += d; cur[1] += 1; roles[role] += d
            a, b = sorted(((round(px, 2), round(py, 2)), (round(x, 2), round(y, 2)))); cur[2].add((a, b))
        elif mv: st['travel'] += 1
        elif d < 0: st['retract'] += 1
    st['layers'] = len(layers); st['fil_mm'] = round(length, 2)
    for k, p in dict(time=r'; (?:model printing time|estimated printing time \(normal mode\)|total estimated time)[^\n]*', rep=r'; (?:filament used \[(?:mm|g)\]|total filament (?:length|weight) \[\w+\])[^\n]*').items():
        st[k] = sorted(set(re.findall(p, raw)))[:4]
    cfg = dict(re.findall(r'^; ([a-z_0-9]+) = (.*)$', raw, re.M))
    return st, layers, dict(roles), body, cfg
a, b = load(Path(sys.argv[1])), load(Path(sys.argv[2]))
for name, side in zip(sys.argv[1:], (a, b)):
    print(name, side[0], {k: round(v) for k, v in side[2].items()})
print('same commands:', a[3] == b[3])
print('shared extrusion segments:', sum(len(x[2] & y[2]) for x, y in zip(a[1], b[1])), 'of', *(sum(len(x[2]) for x in s[1]) for s in (a, b)))
diffs = sorted(abs(x[0] - y[0]) / max(y[0], 1e-9) * 100 for x, y in zip(a[1], b[1]))
print(f'filament difference per layer: median {diffs[len(diffs) // 2]:.3f}%, max {diffs[-1]:.3f}%')
