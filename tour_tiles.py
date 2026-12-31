"""Run after changing any cube face: python3 tour_tiles.py [place keys]
Cut each place's 2048 px cube faces into Pannellum multires tiles (WebP).
images/360/<key>/mr/<level>/<face><row>_<col>.webp  level 1 = 512 px face, 2 = 1024, 3 = 2048; tiles 512 px."""
import os, sys
from multiprocessing import Pool
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images', '360') + '/'
TILE, MAXL = 512, 3
Q = {1: 78, 2: 78, 3: 80}
def one(job):
    key, face = job
    src = Image.open(f'{R}{key}/{face}.jpg').convert('RGB'); S = src.size[0]
    assert S == 2048, (key, face, S)
    n = 0
    for lv in range(1, MAXL + 1):
        res = S >> (MAXL - lv); im = src if res == S else src.resize((res, res), Image.LANCZOS)
        d = f'{R}{key}/mr/{lv}/'; os.makedirs(d, exist_ok=True)
        for y in range(0, res, TILE):
            for x in range(0, res, TILE):
                im.crop((x, y, x + TILE, y + TILE)).save(f'{d}{face}{y // TILE}_{x // TILE}.webp', 'WEBP', quality=Q[lv], method=5)
                n += 1
    return n
if __name__ == '__main__':
    keys = sys.argv[1:] or sorted(k for k in os.listdir(R) if os.path.isdir(R + k))
    with Pool(os.cpu_count()) as p: print(sum(p.map(one, [(k, f) for k in keys for f in 'frbldu'])), 'tiles')
