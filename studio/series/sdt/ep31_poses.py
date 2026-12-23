import sys, pathlib
for _a in pathlib.Path(__file__).resolve().parents:
    if (_a/'engine'/'paths.py').exists(): sys.path.insert(0, str(_a/'engine')); break
import paths, lighting, characters
from stage import shot
from PIL import Image
out = paths.work('ep31'); ims = []
for pose in ('down', 'up', 'wide', 'hold', 'point'):
    a = shot('home', [(characters.ba_lan, 540, 200, dict(eyes='open', mouth='vA', brow=(.25, -.3)), dict(body=pose))], zoom=1.7, focus=(540, 1250))
    ims.append(Image.fromarray((a*255).astype('uint8')).crop((0, 500, 1080, 1700)).resize((432, 480)))
c = Image.new('RGB', (432*5, 480))
for k, i in enumerate(ims): c.paste(i, (k*432, 0))
c.save(out/'poses.png')
