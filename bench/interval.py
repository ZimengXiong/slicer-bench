import ctypes
import os
import select
import struct
import time


class FileTimer:
    def __init__(self, model, output):
        libc = ctypes.CDLL(None, use_errno=True)
        self.fd = libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)
        self.source = libc.inotify_add_watch(self.fd, os.fsencode(model), 0x20)
        self.dest = libc.inotify_add_watch(self.fd, os.fsencode(output.parent), 0x08 | 0x80)
        if min(self.source, self.dest) < 0:
            raise OSError(ctypes.get_errno(), 'inotify')
        self.output = os.fsencode(output.name)
        self.start = self.end = None

    def wait(self, pid):
        pidfd = os.pidfd_open(pid)
        try:
            while True:
                ready, _, _ = select.select([self.fd, pidfd], [], [])
                if self.fd in ready:
                    now = time.perf_counter_ns()
                    data = os.read(self.fd, 65536)
                    pos = 0
                    while pos < len(data):
                        wd, mask, cookie, size = struct.unpack_from('iIII', data, pos)
                        pos += 16
                        name = data[pos:pos+size].rstrip(b'\0')
                        pos += size
                        if wd == self.source and self.start is None:
                            self.start = now
                        if wd == self.dest and name == self.output:
                            self.end = now
                if pidfd in ready:
                    return os.wait4(pid, 0)
        finally:
            os.close(pidfd)
            os.close(self.fd)
