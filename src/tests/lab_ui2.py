# The rest of the lab: a film compared with its prompt, another model, three ideas, then a film ordered with the lab's prompt.
import json, sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)
from automation_client import Automation
B = chr(92)
with Automation(B + B + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    def wait(what, limit=90):
        t = time.time(); time.sleep(.8)
        while time.time() - t < limit:
            s = text('lab_status')
            if any(w in s for w in ('Done', 'No answer', 'ended', 'Stopped')): break
            time.sleep(.3)
        print(f'--- {what}: {s} ({time.time()-t:.0f} s)')
    ui.set('nav_films', True); time.sleep(.4); ui.set('length', 0); ui.set('size', 0); ui.invoke('clear_picture'); time.sleep(.3)
    ui.set('nav_lab', True); time.sleep(.5); ui.invoke('lab_use'); time.sleep(.8)
    print('picture:', text('choose_picture'), text('estimate')); ui.set('attention', 1); time.sleep(.3)
    ui.set('nav_lab', True); time.sleep(.5); keep = [text(i) for i in ('lab_scene', 'lab_moments', 'lab_sounds')]
    ui.invoke('lab_new'); ui.invoke('lab_film'); time.sleep(1.5); print(text('lab_pictures').replace('\r\n', ' '), '|', text('lab_status'))
    ui.set('lab_scene', 'A kitchen. A woman of sixty with grey hair and a red cardigan pours tea.'); ui.set('lab_moments', 'She pours tea.\r\nShe drinks from the cup.'); ui.set('lab_sounds', 'tea')
    ui.invoke('lab_compare'); wait('compare'); print(text('lab_chat')[-900:])
    ui.invoke('lab_clear'); ui.invoke('lab_new'); ui.set('lab_talk', False); ui.set('lab_model', 1); ui.set('lab_task', 1); ui.set('lab_input', 'a grandmother and a very small dragon'); ui.invoke('lab_send'); wait('other model, ideas'); print(text('lab_chat')[-900:])
    ui.set('lab_task', 0); ui.set('lab_model', 0)
    for i, v in zip(('lab_scene', 'lab_moments', 'lab_sounds'), keep): ui.set(i, v)
    ui.set('nav_films', True); time.sleep(.5); ui.invoke('generate'); time.sleep(2.5); print(text('status'), '|', text('progress_text'))
