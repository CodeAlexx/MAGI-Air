# The References box; needs no graphics card.
import json, sys, time
sys.path.insert(0, 'C:/MAGI-Air/AIR/toolkits/desktop'); sys.stdout.reconfigure(encoding='utf-8')
from automation_client import Automation
B = chr(92); P = 'C:' + B + 'MAGI-Air' + B + 'data' + B + 'pictures' + B
bad = 0
def check(name, fine, more=''):
    global bad; bad += not fine; print('ok  ' if fine else 'BAD ', name, more)
with Automation(B + B + '.' + B + 'pipe' + B + 'magi-air-test', connect_timeout=10.0) as ui:
    text = lambda i: ui.get(i).get('text', '')
    shown = lambda: [ui.get(f'ref_preview{n}')['visible'] for n in (1, 2, 3, 4)]
    ui.set('nav_films', True); time.sleep(.3); ui.invoke('clear_references'); time.sleep(.4)
    check('empty', text('ref_names') == 'No references' and shown() == [False] * 4, text('ref_names')); before = text('estimate')
    for f in ('pip-one.png', 'pip-four.png', 'pip-twob.png'):
        ui.answer_file_dialog(paths=[P + f]); ui.invoke('add_reference'); time.sleep(.9)
    check('three added', text('ref_names').split() == ['ref_1', 'pip-one.png', 'ref_2', 'pip-four.png', 'ref_3', 'pip-twob.png'], repr(text('ref_names')))
    check('three shown', shown() == [True, True, True, False], text('status')); print('    time:', before, '->', text('estimate'))
    ui.invoke('remove_reference'); time.sleep(.5); check('one removed', 'ref_3' not in text('ref_names') and shown() == [True, True, False, False])
print('faults:', bad)
