# confirm.py WORD: presses the button WORD of the app's open question.
import ctypes, ctypes.wintypes as w, sys
u = ctypes.windll.user32; T = ctypes.WINFUNCTYPE(ctypes.c_bool, w.HWND, w.LPARAM)
def text(h): b = ctypes.create_unicode_buffer(200); u.GetWindowTextW(h, b, 200); return b.value
def name(h): b = ctypes.create_unicode_buffer(80); u.GetClassNameW(h, b, 80); return b.value
app = ctypes.wintypes.DWORD(); tops = []
u.EnumWindows(T(lambda h, _: (tops.append(h), True)[1]), 0)
main = [h for h in tops if text(h) == 'MAGI-Air' and u.IsWindowVisible(h)]
pids = set()
for h in main: p = w.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(p)); pids.add(p.value)
for h in tops:
    p = w.DWORD(); u.GetWindowThreadProcessId(h, ctypes.byref(p))
    if p.value in pids and u.IsWindowVisible(h):
        kids = []; u.EnumChildWindows(h, T(lambda k, _: (kids.append(k), True)[1]), 0)
        for k in kids:
            if name(k) == 'Button' and text(k).replace('&', '') == sys.argv[1]: print('pressed in', name(h), text(h)); u.PostMessageW(k, 0xF5, 0, 0); sys.exit()
print('no such button')
