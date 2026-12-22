import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths
import lighting, characters
from stage import shot
out = paths.work('pilot'); 
shot('cafe', [(characters.nam, 540, 160, dict(eyes='open', mouth='smile', brow=(.22, -.3)), dict(body='down', holding='cup'))], zoom=1.15, focus=(540, 1085), out=str(out/'wide.png'))
shot('cafe', [(characters.nam, 540, 190, dict(eyes='open', mouth='vA', brow=(.22, -.3)), dict(body='down', holding='cup'))], zoom=1.7, focus=(540, 1250), out=str(out/'close.png'))
print(out)
