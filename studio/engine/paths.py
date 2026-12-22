"""Central paths for the 2D chibi studio (vertical 9:16 by default). Frames go to build/2d/<series>/ (git-ignored)."""
import os, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]            # repo root
STUDIO = pathlib.Path(__file__).resolve().parents[1]
SERIES = os.environ.get('SDT_SERIES', 'sdt')
SERIES_DIR = STUDIO/'series'/SERIES
BG_DIR = SERIES_DIR/'assets'/'backgrounds'
OUTPUT = ROOT/'output'
WORK = ROOT/'build'/'2d'/SERIES
for p in (STUDIO/'engine', SERIES_DIR, SERIES_DIR/'backgrounds'):
    if str(p) not in sys.path: sys.path.insert(0, str(p))
def work(*parts):
    p = WORK.joinpath(*parts); p.mkdir(parents=True, exist_ok=True); return p
