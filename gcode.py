import hashlib
import re
import subprocess
import sys
from pathlib import Path


def body(path):
    text = path.read_bytes().replace(b'\r\n', b'\n')
    return re.sub(rb'\n+', b'\n', re.sub(rb'[ \t]*;[^\n]*', b'', text)).strip()


def digest(path):
    return subprocess.check_output([sys.executable, __file__, path], text=True).strip()


if __name__ == '__main__':
    print(hashlib.sha256(body(Path(sys.argv[1]))).hexdigest()[:16])
