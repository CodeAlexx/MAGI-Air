# Everything of the window that needs no graphics card.
import glob, os, sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8')
from automation_client import Automation
B = chr(92); R = 'C:' + B + 'MAGI-Air' + B
bad = 0
def check(name, fine, more=''):
    global bad; bad += not fine; print('ok  ' if fine else 'BAD ', name, more)
with Automation(B + B + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    ui.set('nav_lab', True); time.sleep(.4)
    check('lab page is seen', ui.get('lab_send')['visible'])
    ui.answer_file_dialog(paths=[R + 'data' + B + 'pictures' + B + 'pip-one.png']); ui.invoke('lab_attach'); time.sleep(1.2)
    check('picture added', 'pip-one.png' in text('lab_pictures'), text('lab_pictures')); check('picture shown', ui.get('lab_preview')['visible'])
    ui.set('lab_scene', 'A test scene\r\nwith two lines'); ui.set('lab_moments', 'One\r\nTwo'); ui.set('lab_sounds', 'rain')
    ui.answer_file_dialog(paths=[R + 'build' + B + 'saved.txt']); ui.invoke('lab_save'); time.sleep(1)
    check('text saved', os.path.exists(R + 'build/saved.txt') and 'MOMENTS\nOne\nTwo' in open(R + 'build/saved.txt').read(), text('lab_status'))
    ui.set('lab_input', 'a question while the card is busy'); ui.invoke('lab_send'); time.sleep(2)
    check('waits for the card', 'Waiting' in text('lab_status'), text('lab_status'))
    ui.invoke('lab_stop'); time.sleep(3)
    check('stop while waiting', 'Stopped' in text('lab_status'), text('lab_status')); check('words come back', 'a question' in text('lab_input'))
    ui.set('nav_films', True); time.sleep(.5); ui.invoke('clear_picture'); time.sleep(.3); ui.set('nav_lab', True); time.sleep(.5); ui.invoke('lab_use'); time.sleep(.6)
    check('films page is seen', ui.get('generate')['visible']); check('scene arrived', text('scene') == 'A test scene\r\nwith two lines', repr(text('scene')))
    check('moments arrived', text('events') == 'One\r\nTwo'); check('sounds arrived', text('sounds') == 'rain'); check('first picture', text('choose_picture') == 'pip-one.png', text('choose_picture'))
    ui.set('sounds', 'thunder'); ui.set('nav_lab', True); time.sleep(.5); ui.invoke('lab_fetch'); time.sleep(.4); check('taken back', text('lab_sounds') == 'thunder')
    ui.invoke('lab_clear'); ui.set('nav_films', True); time.sleep(.5)
    ui.set('width', 700); time.sleep(.5); check('own size', ui.get('size')['selected'] == 5, str(ui.get('size')['selected']))
    ui.set('lora', False); time.sleep(.4); check('16 steps without the add-on', ui.get('steps')['value'] == 16); ui.set('lora', True); time.sleep(.4); check('6 with it', ui.get('steps')['value'] == 6)
    ui.set('size', 0); ui.set('length', 5); time.sleep(.4); print('    30 s:', text('estimate')); ui.set('length', 3); time.sleep(.4); print('    15 s:', text('estimate'))
print('faults:', bad)
