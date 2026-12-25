import hashlib
import re


def body(path):
    text = path.read_bytes().replace(b'\r\n', b'\n')
    return re.sub(rb'\n+', b'\n', re.sub(rb'[ \t]*;[^\n]*', b'', text)).strip()


def digest(path):
    return hashlib.sha256(body(path)).hexdigest()[:16]
