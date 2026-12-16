# Makes the Android launcher icons from icons/icon-512.png
import os, shutil, sys
from PIL import Image
res = sys.argv[1]
shutil.rmtree(os.path.join(res, 'mipmap-anydpi-v26'), ignore_errors=True)
src = Image.open('icons/icon-512.png').convert('RGBA')
for name, size in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    d = os.path.join(res, 'mipmap-' + name)
    os.makedirs(d, exist_ok=True)
    im = src.resize((size, size), Image.LANCZOS)
    im.save(os.path.join(d, 'ic_launcher.png'))
    im.save(os.path.join(d, 'ic_launcher_round.png'))
    fg = os.path.join(d, 'ic_launcher_foreground.png')
    if os.path.exists(fg): os.remove(fg)
print('icons made')
