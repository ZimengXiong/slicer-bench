import ctypes
import subprocess
import time
from ctypes import wintypes

SUSPENDED = 0x4
QUIET_ERRORS = 0x8003


class Accounting(ctypes.Structure):
    _fields_ = [
        ("user", ctypes.c_int64),
        ("kernel", ctypes.c_int64),
        ("period_user", ctypes.c_int64),
        ("period_kernel", ctypes.c_int64),
        ("faults", wintypes.DWORD),
        ("processes", wintypes.DWORD),
        ("active", wintypes.DWORD),
        ("terminated", wintypes.DWORD),
    ]


class Memory(ctypes.Structure):
    _fields_ = [
        ("size", wintypes.DWORD),
        ("faults", wintypes.DWORD),
        ("peak", ctypes.c_size_t),
        ("rest", ctypes.c_size_t * 7),
    ]


def run(args, log, env, cap):
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    ntdll = ctypes.WinDLL("ntdll")

    def call(function, types, *values):
        function.argtypes = types
        if not function(*values):
            raise ctypes.WinError(ctypes.get_last_error())

    kernel.SetErrorMode(QUIET_ERRORS)
    kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    kernel.CreateJobObjectW.restype = wintypes.HANDLE
    job = kernel.CreateJobObjectW(None, None)
    start = time.perf_counter_ns()
    proc = subprocess.Popen(
        args,
        stdin=subprocess.DEVNULL,
        stdout=log,
        stderr=log,
        env=env,
        creationflags=SUSPENDED,
    )
    handle = int(proc._handle)
    call(
        kernel.AssignProcessToJobObject, [wintypes.HANDLE, wintypes.HANDLE], job, handle
    )
    ntdll.NtResumeProcess.argtypes = [wintypes.HANDLE]
    ntdll.NtResumeProcess(handle)
    expired = False
    try:
        proc.wait(cap)
    except subprocess.TimeoutExpired:
        expired = True
    wall = (time.perf_counter_ns() - start) / 1e9
    usage = Accounting()
    call(
        kernel.QueryInformationJobObject,
        [
            wintypes.HANDLE,
            ctypes.c_int,
            ctypes.c_void_p,
            wintypes.DWORD,
            ctypes.c_void_p,
        ],
        job,
        1,
        ctypes.byref(usage),
        ctypes.sizeof(usage),
        None,
    )
    memory = Memory(size=ctypes.sizeof(Memory))
    call(
        kernel.K32GetProcessMemoryInfo,
        [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD],
        handle,
        ctypes.byref(memory),
        memory.size,
    )
    call(kernel.TerminateJobObject, [wintypes.HANDLE, wintypes.UINT], job, 1)
    proc.wait()
    call(kernel.CloseHandle, [wintypes.HANDLE], job)
    return {
        "code": proc.returncode,
        "expired": expired,
        "processes": usage.processes,
        "wall_s": wall,
        "cpu_s": (usage.user + usage.kernel) / 1e7,
        "peak_rss_kib": memory.peak // 1024,
    }
