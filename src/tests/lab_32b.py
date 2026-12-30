# The largest language model once, with a new idea while an old prompt stands on the right.
import sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)
from automation_client import Automation
B = chr(92)
with Automation(B + B + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    ui.set('nav_lab', True); time.sleep(.5); ui.invoke('lab_new'); ui.invoke('lab_clear'); ui.set('lab_model', 2)
    ui.set('lab_input', 'a baker opens the shop before sunrise and a stray child looks through the window'); ui.invoke('lab_send'); t = time.time(); last = ''
    while time.time() - t < 560:
        s = text('lab_status'); k = s.split(',')[0]
        if k != last: print(f'{time.time()-t:.0f} s', s); last = k
        if any(w in s for w in ('Done', 'No answer', 'ended', 'Stopped')): break
        time.sleep(.5)
    print(text('lab_scene')); print(text('lab_moments')); print(text('lab_sounds'))
