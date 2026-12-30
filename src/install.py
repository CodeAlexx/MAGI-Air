# After build.cmd: makes the program a window program (no console) and puts it and the layout in place.
import shutil, struct
b = bytearray(open('C:/MAGI-Air/build/MAGI-Air.exe', 'rb').read())
pe = struct.unpack_from('<I', b, 60)[0]
struct.pack_into('<H', b, pe + 24 + 68, 2)
open('C:/MAGI-Air/MAGI-Air.exe', 'wb').write(b)
for f in ('desktop.ui', 'desktop.css'): shutil.copyfile('C:/MAGI-Air/src/' + f, 'C:/MAGI-Air/share/' + f)
print('installed')
