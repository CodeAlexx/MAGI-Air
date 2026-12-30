# drive.py start|move X Y|list|get ID|set ID JSON|invoke ID|file PATH|shot OUT.png|close : works the window through its own test channel, for tests.
import ctypes, ctypes.wintypes as w, json, os, subprocess, sys, time
B = chr(92)
END = B + B + '.' + B + 'pipe' + B + 'magi-air-test'
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop')
sys.stdout.reconfigure(encoding='utf-8')
u = ctypes.windll.user32; u.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
HOME = os.environ.get('MAGI_HOME', 'C:/MAGI-Air')  # a test copy; only the window of that program is touched, never another one's
def program(h):
    n = w.DWORD(); u.GetWindowThreadProcessId(w.HWND(h), ctypes.byref(n)); k = ctypes.windll.kernel32; k.OpenProcess.restype = w.HANDLE
    p = w.HANDLE(k.OpenProcess(0x1000, False, n.value)); b = ctypes.create_unicode_buffer(500); z = w.DWORD(500)
    k.QueryFullProcessImageNameW(p, 0, b, ctypes.byref(z)); k.CloseHandle(p); return b.value.replace(B, '/').lower()
def window():
    found = []
    def each(h, _):
        t = ctypes.create_unicode_buffer(200); u.GetWindowTextW(h, t, 200)
        if t.value == 'MAGI-Air' and u.IsWindowVisible(h) and program(h).startswith(HOME.lower() + '/'): found.append(h)
        return True
    u.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)(each), 0)
    return found[0] if found else None
c = sys.argv[1]
if c == 'start':
    front = u.GetForegroundWindow()
    env = dict(os.environ, AIR_UI_AUTOMATION=END)
    log = open(HOME + '/window.log', 'w')
    p = subprocess.Popen([HOME + '/MAGI-Air.exe'], env=env, stdout=log, stderr=log, creationflags=0x208)
    for _ in range(200):
        h = window()
        if h: break
        time.sleep(.03)
    if h: u.SetWindowPos(h, 1, -4000, 0, 0, 0, 0x11); u.SetForegroundWindow(front)
    print('process', p.pid, 'window', h)
elif c == 'move': u.SetWindowPos(window(), 1, int(sys.argv[2]), int(sys.argv[3]), 0, 0, 0x11)
elif c in ('tile', 'line'):
    KIND = 'SysListView32' if c == 'tile' else 'ListBox'
    #  # tile X Y: a click in the grid of films, in its own coordinates
    kids = []
    def each(h, _):
        t = ctypes.create_unicode_buffer(100); u.GetClassNameW(h, t, 100)
        if t.value == KIND: kids.append(h)
        return True
    u.EnumChildWindows(window(), ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)(each), 0)
    at = int(sys.argv[3]) << 16 | int(sys.argv[2]); u.PostMessageW(kids[0], 0x201, 1, at); u.PostMessageW(kids[0], 0x202, 0, at); print(len(kids))
elif c == 'close': u.PostMessageW(window(), 0x10, 0, 0)
elif c == 'shot':
    from ctypes import windll
    from PIL import Image
    h = window(); r = w.RECT(); u.GetWindowRect(h, ctypes.byref(r)); W, H = r.right - r.left, r.bottom - r.top
    g = windll.gdi32; dc = u.GetWindowDC(h); m = g.CreateCompatibleDC(dc); b = g.CreateCompatibleBitmap(dc, W, H); g.SelectObject(m, b)
    u.PrintWindow(h, m, 2)
    head = (ctypes.c_uint32 * 10)(40, W, (-H) & 0xffffffff, 1 | 32 << 16, 0, 0, 0, 0, 0, 0)
    buf = ctypes.create_string_buffer(W * H * 4); g.GetDIBits(m, b, 0, H, buf, head, 0)
    Image.frombuffer('RGB', (W, H), buf, 'raw', 'BGRX', 0, 1).save(sys.argv[2]); print(W, H)
else:
    from automation_client import Automation
    with Automation(END, connect_timeout=10.0) as ui:
        out = (ui.list() if c == 'list' else ui.get(sys.argv[2]) if c == 'get' else ui.set(sys.argv[2], json.loads(sys.argv[3])) if c == 'set'
               else ui.invoke(sys.argv[2]) if c == 'invoke' else ui.answer_file_dialog(paths=[sys.argv[2]]))
    print(json.dumps(out, ensure_ascii=False))
