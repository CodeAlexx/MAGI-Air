# The right-click menu of the Films list, on the newest films; needs no graphics card. Leaves the films as they were.
import ctypes, ctypes.wintypes as w, glob, subprocess, json, os, sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8')
from automation_client import Automation
B = chr(92); u = ctypes.windll.user32; u.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4)); bad = 0
u.FindWindowExW.restype = w.HWND; u.FindWindowExW.argtypes = [w.HWND, w.HWND, w.LPCWSTR, w.LPCWSTR]
u.PostMessageW.argtypes = [w.HWND, w.UINT, w.WPARAM, w.LPARAM]
u.ClientToScreen.argtypes = [w.HWND, ctypes.c_void_p]
EACH = ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)
def check(name, fine, more=''):
    global bad; bad += not fine; print('ok  ' if fine else 'BAD ', name, more)
def name_of(h):
    t = ctypes.create_unicode_buffer(100); u.GetClassNameW(h, t, 100); return t.value
grid = []
def child(h, _):
    if name_of(h) == 'SysListView32': grid.append(h)
    return True
def top(h, _):
    t = ctypes.create_unicode_buffer(100); u.GetWindowTextW(h, t, 100)
    if t.value == 'MAGI-Air' and u.IsWindowVisible(h): u.EnumChildWindows(h, EACH(child), 0)
    return True
u.EnumWindows(EACH(top), 0); grid = grid[0]
mine = u.GetWindowThreadProcessId(grid, None)
def popup():
    h = None
    while True:
        h = u.FindWindowExW(None, h, '#32768', None)
        if not h or (u.GetWindowThreadProcessId(h, None) == mine and u.IsWindowVisible(h)): return h
def point(x, y):
    p = w.POINT(x, y); u.ClientToScreen(grid, ctypes.byref(p)); return (p.y & 0xffff) << 16 | (p.x & 0xffff)
def open_at(x, y):
    u.PostMessageW(grid, 0x7B, grid, point(x, y))
    for _ in range(30):
        if popup(): return True
        time.sleep(.03)
    return False
def choose(n):
    for _ in range(n): u.PostMessageW(grid, 0x100, 0x28, 0)
    u.PostMessageW(grid, 0x100, 0x0D, 0); time.sleep(1.0)
def press(x, y):
    u.PostMessageW(grid, 0x201, 1, y << 16 | x); u.PostMessageW(grid, 0x202, 0, y << 16 | x); time.sleep(.6)
newest = sorted(glob.glob('C:/MAGI-Air/films/*.json'))
with Automation(B * 2 + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    chosen = lambda: ui.get('films')['selected_key']
    ui.set('nav_films', True); time.sleep(.3); press(70, 50); key = chosen(); film = json.load(open(f'C:/MAGI-Air/films/{key}.json', encoding='utf-8'))
    check('menu opens on a film', open_at(70, 50)); time.sleep(.2)
    if len(sys.argv) > 1:
        from PIL import Image
        h = popup(); r = w.RECT(); u.GetWindowRect(h, ctypes.byref(r)); W, H = r.right - r.left, r.bottom - r.top; g = ctypes.windll.gdi32
        dc = u.GetWindowDC(h); m = g.CreateCompatibleDC(dc); b = g.CreateCompatibleBitmap(dc, W, H); g.SelectObject(m, b); u.PrintWindow(h, m, 2)
        head = (ctypes.c_uint32 * 10)(40, W, (-H) & 0xffffffff, 1 | 32 << 16, 0, 0, 0, 0, 0, 0); buf = ctypes.create_string_buffer(W * H * 4); g.GetDIBits(m, b, 0, H, buf, head, 0)
        Image.frombuffer('RGB', (W, H), buf, 'raw', 'BGRX', 0, 1).save(sys.argv[1])
    ui.set('scene', 'nothing'); ui.set('seed', '7'); time.sleep(.3)
    choose(3); check('use prompt', text('scene').split() == film['scene'].split() and text('seed') == '7', text('status'))
    open_at(70, 50); choose(4); check('use seed', text('seed') == str(film['seed']), text('seed'))
    ui.set('scene', 'nothing'); open_at(70, 50); choose(5); check('use all settings', text('scene').split() == film['scene'].split(), text('status'))
    def shell(c, given=None): return subprocess.run(['powershell.exe', '-NoProfile', '-Command', '[Console]::OutputEncoding=[Text.Encoding]::UTF8;[Console]::InputEncoding=[Text.Encoding]::UTF8;' + c], input=given, capture_output=True, encoding='utf-8').stdout
    was = shell('Get-Clipboard -Raw'); open_at(70, 50); choose(6); got = shell('Get-Clipboard -Raw')
    check('copy prompt', got.split() == (film['scene'] + ' ' + film['events'] + ' ' + film['sounds']).split(), text('status'))
    if was.strip(): shell('[Console]::In.ReadToEnd() | Set-Clipboard', was)
    before = [i['label'] for i in ui.get('films')['items']]
    press(70, 330); other = chosen(); open_at(70, 330); choose(2); items = ui.get('films')['items']
    check('star goes to the top and stays chosen', items[0]['key'] == other and items[0]['label'].startswith('★') and chosen() == other, items[0]['label'])
    ui.invoke('reuse'); time.sleep(.5); open_at(70, 50) ; choose(2); check('star off again', [i['label'] for i in ui.get('films')['items']] == before)
    press(70, 50); at = 330 << 16 | 70; u.PostMessageW(grid, 0x204, 2, at); u.PostMessageW(grid, 0x205, 0, at); time.sleep(.6)
    if popup(): u.PostMessageW(grid, 0x100, 0x1B, 0); time.sleep(.3)
    check('the right button chooses the film under it', chosen() == other)
    check('no menu beside the tiles', not open_at(2, 2))
print('faults:', bad)
