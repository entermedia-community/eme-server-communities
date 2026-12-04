"""Small copies of the Featured eME apps screenshots. Run from webapp/site/emeworld
after adding or replacing a screenshot. Originals are left alone (used for the large view)."""
import glob
import os
from PIL import Image

SRC = 'overview/gallery'
os.makedirs(f'{SRC}/web', exist_ok=True)
os.makedirs(f'{SRC}/thumbs', exist_ok=True)

for path in sorted(glob.glob(f'{SRC}/[0-9][0-9]_*.png')):
    name = os.path.splitext(os.path.basename(path))[0]
    im = Image.open(path).convert('RGB')

    # slide on the page: at most 1600 wide
    web = im.copy()
    web.thumbnail((1600, 1600), Image.LANCZOS)
    web.save(f'{SRC}/web/{name}.webp', quality=82, method=6)

    # thumbnail: 3:2 from the top left, twice the displayed size
    w, h = im.size
    cw, ch = (w, round(w * 2 / 3)) if h * 3 >= w * 2 else (round(h * 3 / 2), h)
    im.crop((0, 0, cw, ch)).resize((264, 176), Image.LANCZOS).save(f'{SRC}/thumbs/{name}.webp', quality=80, method=6)
