# After build.cmd: makes the program a window program (no console) and puts it and the layout in place.
import shutil, struct
b = bytearray(open('C:/MAGI-Air/build/MAGI-Air.exe', 'rb').read())
pe = struct.unpack_from('<I', b, 60)[0]
struct.pack_into('<H', b, pe + 24 + 68, 2)
open('C:/MAGI-Air/MAGI-Air.exe', 'wb').write(b)
for f in ('desktop.ui', 'desktop.css'): shutil.copyfile('C:/MAGI-Air/src/' + f, 'C:/MAGI-Air/share/' + f)
for d in ('air-native-shell', 'air-native-dialogs', 'air-ui-host'): shutil.copyfile('D:/AIR-builds/airc-magi2/b/bin/' + d + '.dll', 'C:/MAGI-Air/' + d + '.dll')
shutil.copyfile('D:/AIR-builds/magi2/ui/air-ui.exe', 'C:/MAGI-Air/MAGI-Air-UI.exe')
print('installed')
