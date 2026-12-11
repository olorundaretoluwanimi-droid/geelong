"""Thumbnails A/B/C for Works Town Ep. 3 (Ford Geelong) in the locked style (wt_style.py; fonts from klaude/workstown-title/fonts).
A: 11 DAYS LEFT. over the 1926 plant (SLV, Airspy, out of copyright), cool blue-grey. B: SHE ASKED FOR IT. over a 1934 coupe utility (GTHO, PD), warm.
C: THEY BUILT THE HEART. over Sievers' 1951 engine-block photo (SLV, out of copyright), neutral, lifted shadows — the plan's NAA 1956 photo exists
only as a 450 px preview, too small for 1280 px without upscaling, so C uses this sharp 1951 Geelong photo instead (tag 1951)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(H)
F = os.path.join(H, '..', '..', 'workstown-title', 'fonts')
import wt_style as S, tag as TG
S.ANTON = os.path.join(F, 'Anton-Regular.ttf'); S.STAMP = os.path.join(F, 'texgyreadventor-bold.otf'); TG.STAMP = S.STAMP
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
os.makedirs('out', exist_ok=True)
CAP = 'FORD GEELONG, VIC · 1925–2016'
def fit(name, fx=.5, fy=.5, z=1.0):
    im = Image.open(f'../assets/{name}.jpg').convert('RGB'); r = S.W / S.H
    w, h = (im.width, round(im.width / r)) if im.width / im.height < r else (round(im.height * r), im.height)
    w, h = round(w / z), round(h / z); x0, y0 = round((im.width - w) * fx), round((im.height - h) * fy)
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((S.W, S.H), Image.LANCZOS)
def sharpen(im): return im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
def grade(im, mode):
    a = np.asarray(im).astype(np.float32) / 255; g = a.mean(2, keepdims=True)
    if mode == 'cool': a = g * np.array([.86, .95, 1.08]) * 1.0
    elif mode == 'warm': a = a * np.array([1.06, 1.0, .9])
    else: a = .06 + a * .94   # neutral, lifted shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def tagged(c, text, x=48, y=478, d=150):
    t = TG.tag(d, text, seed=3, size=.42 if len(text) <= 2 else .3, font=S.STAMP).convert('RGBA'); c = c.convert('RGBA')
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); mk = t.split()[3].filter(ImageFilter.GaussianBlur(12)); sh.paste((0, 0, 0, 170), (x + 14, y + 22), mk); c.alpha_composite(sh); c.alpha_composite(t, (x, y))
    return c.convert('RGB')
# A — 11 DAYS LEFT.
a = grade(sharpen(S.pop(fit('s_ie1059955', .75, .55, 1.15), color=1.0, contrast=1.1)), 'cool'); a = S.grad(a, left=700, lmax=200, bottom=300, bmax=200)
a, _ = S.words(a, [[('11 ', S.BRASS), ('DAYS', S.WHITE)], [('LEFT.', S.WHITE)]], 60, 60, 620, start=175); a = tagged(a, '11'); S.finish(a, CAP, 'out/thumb_A.jpg')
# B — SHE ASKED FOR IT.
b = grade(sharpen(S.pop(fit('c_ute34', .7, .55, 1.0))), 'warm'); b = S.grad(b, left=700, lmax=220, bottom=300, bmax=200)
b, _ = S.words(b, [[('SHE ', S.WHITE), ('ASKED', S.BRASS)], [('FOR IT.', S.WHITE)]], 60, 60, 640, start=180); b = tagged(b, '1934'); S.finish(b, CAP, 'out/thumb_B.jpg')
# C — THEY BUILT THE HEART.
c = grade(sharpen(S.pop(fit('s_ie5695769', .93, .3, 1.12), color=1.0, contrast=1.08)), 'neutral'); c = S.grad(c, left=720, lmax=220, bottom=300, bmax=200)
c, _ = S.words(c, [[('THEY BUILT', S.WHITE)], [('THE ', S.WHITE), ('HEART.', S.BRASS)]], 60, 60, 560, start=150); c = tagged(c, '1951'); S.finish(c, CAP, 'out/thumb_C.jpg')
for k in 'ABC': Image.open(f'out/thumb_{k}.jpg').resize((160, 90), Image.LANCZOS).save(f'out/phone_{k}.png')
print('thumbs A B C')
