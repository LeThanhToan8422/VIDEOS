import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths, lighting, characters
from stage import shot
out = paths.work('ep31'); L = characters.ba_lan
shot('home', [(L, 400, 170, dict(eyes='open', mouth='smile', brow=(.2, -.3)), dict(body='down'))], zoom=1.0, focus=(540, 1000), out=str(out/'home_wide.png'))
shot('home', [(L, 400, 190, dict(eyes='open', mouth='vA', brow=(.2, -.3)), dict(body='up'))], zoom=1.6, focus=(540, 1250), out=str(out/'home_close.png'))
shot('goldshop', [(L, 540, 150, dict(eyes='open', mouth='smile', brow=(.2, -.3)), dict(body='down'))], zoom=1.0, focus=(540, 1000), out=str(out/'shop_wide.png'))
print(out)
