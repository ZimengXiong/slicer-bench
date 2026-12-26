import re
import sys
from pathlib import Path

path = Path(sys.argv[1])
source = path.read_text()
start = source.index('crc = t[7 * 256 +')
end = source.index('i += 8', start)
terms = [term.strip() for term in source[start:end].removeprefix('crc =').split(' ^ ')]
assert len(terms) == 8
lines = []
for term in terms:
    index = re.fullmatch(r't\[(.*)\]', term)[1]
    operator = '^=' if lines else '='
    lines.append(f'crc {operator} t[{index}]')
path.write_text(source[:start] + '\n'.join(lines) + '\n' + source[end:])
