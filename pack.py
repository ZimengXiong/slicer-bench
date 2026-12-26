import json
import struct
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from run import models, prepare



def measured(path):
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 80)[0]
    assert len(data) == 84 + count * 50
    coords = [v for face in struct.iter_unpack("<12x9f2x", data[84:]) for v in zip(*[iter(face)] * 3)]
    low = tuple(map(min, zip(*coords)))
    dims = [max(axis) - a for axis, a in zip(zip(*coords), low)]
    return path, low, dims, count


def voron():
    parts = [measured(path) for path in sorted(models(), key=lambda p: p.parts)]
    assert len(parts) == 155
    return parts


def export(layout, size, folder, margin=5):
    folder.mkdir(exist_ok=True, parents=True)
    print(folder, len(layout))
    dx = (size - max(x+w for _, _, x, y, w, d, h in layout))/2
    dy = (size - max(y+d for _, _, x, y, w, d, h in layout))/2
    assert min(dx, dy) > margin
    print(dx, dy, max(p[-1] for p in layout))
    boxes = []
    with open(folder / 'plate.stl', 'wb') as stl, ZipFile(folder / 'plate.3mf', 'w', ZIP_DEFLATED, compresslevel=1) as archive:
        stl.write(struct.pack('<80xI', sum((p[0].stat().st_size-84)//50 for p in layout)))
        archive.writestr('[Content_Types].xml', '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        archive.writestr('_rels/.rels', '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        with archive.open('3D/3dmodel.model','w') as xml:
            xml.write(b'<model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>')
            for i, (path, low, x, y, w, d, h) in enumerate(layout, 1):
                x += dx
                y += dy
                boxes.append([x, y, x+w, y+d, h])
                shift = (x-low[0], y-low[1], -low[2])
                data = bytearray(path.read_bytes()[84:])
                vertices = {}
                faces = []
                for j in range(12, len(data), 50):
                    face = []
                    for k in (j, j+12, j+24):
                        v = struct.unpack_from('<3f', data, k)
                        struct.pack_into('<3f', data, k, *(a+b for a,b in zip(v, shift)))
                        point = struct.unpack_from('<3f', data, k)
                        face.append(vertices.setdefault(point, len(vertices)))
                    faces.append(tuple(face))
                stl.write(data)
                xml.write(f'<object id="{i}" type="model" name="part{i}"><mesh><vertices>'.encode())
                xml.write(''.join('<vertex x="%.9g" y="%.9g" z="%.9g"/>' % v for v in vertices).encode())
                xml.write(b'</vertices><triangles>')
                xml.write(''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % f for f in faces).encode())
                xml.write(b'</triangles></mesh></object>')
            xml.write(b'</resources><build>')
            xml.write(''.join(f'<item objectid="{i}"/>' for i in range(1,len(layout)+1)).encode())
            xml.write(b'</build></model>')
    (folder / 'parts.txt').write_text(''.join(p[0].as_posix().removeprefix('kit/STLs/')+'\n' for p in layout), newline='\n')
    (folder / 'boxes.txt').write_text(''.join(' '.join(map(str,b))+'\n' for b in boxes), newline='\n')


if __name__ == '__main__':
    prepare()
    parts = voron()
    if '--sample' in sys.argv:
        ordered = sorted(parts, key=lambda p: p[2][2])
        parts = []
        for i in range(4):
            group = sorted(ordered[i*155//4:(i+1)*155//4], key=lambda p:p[3])
            parts.extend(group[(2*j+1)*len(group)//8] for j in range(4))
    if '--nine' in sys.argv:
        plates = [[]]
        x = y = row = 0
        for path, low, (w, d, h), count in sorted(parts, key=lambda p: (-p[2][1], -p[2][0])):
            if x + w > 330:
                y += row + 4.01
                x = row = 0
            if y + d > 330:
                plates.append([])
                x = y = row = 0
            assert max(w, d) <= 330
            plates[-1].append((path, low, x, y, w, d, h))
            row = max(row, d)
            x += w + 4.01
        assert len(plates) == 9, len(plates)
        wanted = sys.argv[sys.argv.index('--nine')+1:]
        for i, layout in enumerate(plates, 1):
            if not wanted or str(i) in wanted:
                export(layout, 350, Path('nine') / str(i))
        sys.exit()

    layout = []
    x = y = row = 0
    for path, low, (w, d, h), count in sorted(parts, key=lambda p: -p[2][1]):
        if x + w > (350 if len(parts)==16 else 1050):
            y += row + 4.01
            x = row = 0
        layout.append((path, low, x, y, w, d, h))
        row = max(row, d)
        x += w + 4.01
    export(layout, 1200, Path('.'))
    machine = json.loads(Path('../configs/machine.json').read_text())
    machine['printable_area'] = ['0x0','1200x0','1200x1200','0x1200']
    Path('large.json').write_text(json.dumps(machine))
