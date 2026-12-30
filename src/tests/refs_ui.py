# The References box, the frame rate, 720p and several films at once; needs no graphics card. MAGI_HOME: a test copy. FOLDER holds
# a.mp4 (3.3 s with sound), s.mp3 (4.2 s) and short.mp3 (under 2 s).   refs_ui.py FOLDER
import json, os, sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8')
from automation_client import Automation
B = chr(92); P = os.environ.get('MAGI_HOME', 'C:/MAGI-Air').replace('/', B) + B + 'data' + B + 'pictures' + B; M = sys.argv[1].replace('/', B) + B
bad = 0
def check(name, fine, more=''):
    global bad; bad += not fine; print('ok  ' if fine else 'BAD ', name, more)
with Automation(B + B + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    shown = lambda: [ui.get(f'ref_preview{n}')['visible'] for n in (1, 2, 3, 4)]
    def add(*f): ui.answer_file_dialog(paths=list(f)); ui.invoke('add_reference'); time.sleep(1.2)
    ui.set('nav_films', True); time.sleep(.3); ui.invoke('clear_references'); time.sleep(.4)
    check('empty', text('ref_names') == 'No references' and shown() == [False] * 4, text('ref_names')); before = text('estimate')
    add(P + 'pip-one.png', P + 'pip-four.png'); check('two pictures at once', text('ref_names').split() == ['ref_1', 'pip-one.png', 'ref_2', 'pip-four.png'], repr(text('ref_names')))
    add(M + 's.mp3'); check('a sound', 'ref_3   s.mp3   (sound, 4 s)' in text('ref_names'), text('status'))
    add(M + 'a.mp4'); check('a film', 'ref_4   a.mp4   (film, 3 s)' in text('ref_names'), text('status')); print('    time:', before, '->', text('estimate'))
    check('only pictures are shown', shown() == [True, True, False, False])
    add(M + 'short.mp3'); check('too short is refused', 'ref_5' not in text('ref_names'), text('status'))
    add(*[P + 'pip-one.png'] * 49); check('fifty pictures, not more', text('ref_names').count('.png') == 50 and '50' in text('status'), text('status'))
    ui.invoke('remove_reference'); time.sleep(.6); check('one removed', text('ref_names').count('.png') == 49)
    ui.invoke('clear_references'); time.sleep(.5); one = text('estimate')
    ui.set('fast', True); time.sleep(.5); check('25 a second takes longer', text('estimate') != one, one + ' -> ' + text('estimate')); ui.set('fast', False)
    ui.set('together', 3); time.sleep(.5); check('three at once', 'for the 3 films together' in text('estimate'), text('estimate')); ui.set('together', 1)
    ui.set('size', 5); time.sleep(.5); check('720p', (ui.get('width').get('value'), ui.get('height').get('value')) == (1280, 720), text('estimate')); ui.set('size', 0); time.sleep(.3)
print('faults:', bad)
