# Works the Prompt Lab through the window with a real model; every line says what came back and how long it took.
import json, sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8')
from automation_client import Automation
B = chr(92)
with Automation(B + B + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    def wait(what, limit=75):
        t = time.time(); time.sleep(.8)
        while time.time() - t < limit:
            s = text('lab_status')
            if any(w in s for w in ('Done', 'No answer', 'ended', 'Stopped')): break
            time.sleep(.3)
        print(f'--- {what}: {s} ({time.time()-t:.0f} s)')
    ui.set('nav_lab', True); time.sleep(.5); ui.invoke('lab_new'); ui.set('lab_talk', False); ui.set('lab_scene', ''); ui.set('lab_moments', ''); ui.set('lab_sounds', '')
    ui.set('nav_lab', True); time.sleep(.5); ui.answer_file_dialog(paths=['C:' + B + 'MAGI-Air' + B + 'data' + B + 'pictures' + B + 'pip-one.png']); ui.invoke('lab_attach'); time.sleep(1.5)
    print(text('lab_pictures'))
    ui.invoke('lab_describe'); wait('describe'); print(text('lab_chat')[-700:])
    ui.set('lab_talk', True); ui.set('lab_input', 'He should find an umbrella. What could go wrong with it?'); ui.invoke('lab_send'); wait('talk'); print(text('lab_chat')[-600:])
    ui.invoke('lab_write'); time.sleep(2.0); ui.invoke('lab_stop'); wait('stop')
    ui.invoke('lab_write'); wait('write'); print(text('lab_scene')); print(text('lab_moments')); print(text('lab_sounds'))
