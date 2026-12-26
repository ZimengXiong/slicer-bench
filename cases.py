import hashlib
import json
import random
import struct
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from run import prepare

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT / 'cases.json').read_text())
MODELS = json.loads((ROOT / 'models.json').read_text())
TURNS = {'z+': lambda x, y, z: (x, y, z), 'x-': lambda x, y, z: (z, y, -x)}
XL_BED, XL_GAP, XL_PARTS = 344, 3.5, 60


def folder(case):
    return Path('nine') / str(case) if str(case).isdigit() else Path('cases') / case


def profile(case):
    return CASES[case]['profile'] if case in CASES else 'standard'


def order(case):
    return int(case) if str(case).isdigit() else list(CASES).index(case)


def download(name):
    item = MODELS[name]
    for delay in (2, 5, 10, 20, 30, 40, None):
        try:
            data = subprocess.run(['curl', '-fsSL', '--max-time', '60', item['url']], check=True, stdout=subprocess.PIPE).stdout
            break
        except subprocess.CalledProcessError as error:
            print(name, repr(error), flush=True)
            if delay is None:
                raise RuntimeError(f'{name}: {error!r}') from None
            time.sleep(delay * random.uniform(0.7, 1.3))
    assert hashlib.sha256(data).hexdigest() == item['sha256'], name
    return data


def single(case, name, scale):
    import pack
    data = download(name)
    count = struct.unpack_from('<I', data, 80)[0]
    turn = TURNS[MODELS[name]['turn']]
    target = Path('models') / f'{case}.stl'
    target.parent.mkdir(exist_ok=True)
    with target.open('wb') as f:
        f.write(struct.pack('<80xI', count))
        for face in struct.iter_unpack('<12x9f2x', data[84:84 + 50 * count]):
            f.write(struct.pack('<12x9f2x', *(v * scale for i in (0, 3, 6) for v in turn(*face[i:i + 3]))))
    path, low, (w, d, h), _ = pack.measured(target)
    return [(path, low, 0, 0, w, d, h)]


def solid(path):
    data = path.read_bytes()
    total = 0
    for ax, ay, az, bx, by, bz, cx, cy, cz in struct.iter_unpack('<12x9f2x', data[84:]):
        total += ax * (by * cz - bz * cy) - ay * (bx * cz - bz * cx) + az * (bx * cy - by * cx)
    return total / 6


def full():
    import pack
    parts = pack.voron()
    parts.sort(key=lambda p: (-solid(p[0]) / (p[2][0] + XL_GAP) / (p[2][1] + XL_GAP), p[0].parts))
    free, layout = [(0, 0, XL_BED + XL_GAP, XL_BED + XL_GAP)], []
    for path, low, (w, d, h), _ in parts:
        spots = [(min(fw - w, fd - d), y, x) for x, y, fw, fd in free if fw >= w + XL_GAP and fd >= d + XL_GAP]
        if not spots or len(layout) == XL_PARTS:
            continue
        _, y, x = min(spots)
        layout.append((path, low, x, y, w, d, h))
        right, back, split = x + w + XL_GAP, y + d + XL_GAP, []
        for fx, fy, fw, fd in free:
            if x >= fx + fw or right <= fx or y >= fy + fd or back <= fy:
                split.append((fx, fy, fw, fd))
                continue
            split += [(fx, fy, x - fx, fd), (right, fy, fx + fw - right, fd), (fx, fy, fw, y - fy), (fx, back, fw, fy + fd - back)]
        split = [r for r in dict.fromkeys(split) if r[2] > 10 and r[3] > 10]
        free = [a for a in split if not any(a != b and a[0] >= b[0] and a[1] >= b[1] and a[0] + a[2] <= b[0] + b[2]
                                            and a[1] + a[3] <= b[1] + b[3] for b in split)]
    return layout


def build(case):
    import pack
    item = CASES[case]
    layout = full() if 'pack' in item else single(case, item['model'], item.get('scale', 1))
    pack.export(layout, 350, folder(case), margin=1)
    return case, {name: hashlib.sha256((folder(case) / name).read_bytes()).hexdigest() for name in ('plate.stl', 'boxes.txt')}


if __name__ == '__main__':
    prepare()
    known = dict(reversed(line.split()) for line in (ROOT / 'plates.sha256').read_text().splitlines())
    with ProcessPoolExecutor(4) as pool:
        for case, sums in pool.map(build, [case for case in sys.argv[1:] if case != '--new']):
            for name, value in sums.items():
                path = (folder(case) / name).as_posix()
                print(value, path, flush=True)
                assert known.get(path) == value or '--new' in sys.argv, path
