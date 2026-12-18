"""Rebuilds every web image from the original Facebook downloads in src/fb/.
Full size: the photo's own resolution (long side capped at 2000), WebP q86.
-sm: long side 900, WebP q80, only for the small spiral cards."""
from PIL import Image, ImageFilter
import glob, os
SRC, OUT = 'src/fb', 'assets/img'
# not used: p029 phone screenshot, p034 AI logo graphic, p048 institute logo, p099 collage (handled below),
# p213 duplicate, and p166/p168-p173 (studio shots that look reposted, not from their kitchen)
SKIP = {'p029', 'p034', 'p048', 'p099', 'p213', 'p166', 'p168', 'p169', 'p170', 'p171', 'p172', 'p173'}
for f in glob.glob(f'{OUT}/p*.webp'): os.remove(f)

def save(im, path, q, long_side=None):
    im = im.convert('RGB')
    if long_side and max(im.size) > long_side:
        im.thumbnail((long_side, long_side), Image.LANCZOS)
    im.save(path, 'WEBP', quality=q, method=6)
    return im.size

for f in sorted(glob.glob(f'{SRC}/p*.jpg')):
    n = os.path.basename(f)[:-4]
    if n in SKIP: continue
    im = Image.open(f)
    a = save(im, f'{OUT}/{n}.webp', 86, 2000); b = save(im, f'{OUT}/{n}-sm.webp', 80, 900)
    print(n, a, b)

# THEN: the yellow '9' birthday cake, left photo of their own then-and-now post (p099)
col = Image.open(f'{SRC}/p099.jpg').convert('RGB')
then = col.crop((0, 274, 268, 542))                      # 268 x 268, square
px = then.load()                                         # their 'Then' label overlaps the dark corner: repaint it dark
dark = then.crop((150, 4, 200, 30)).resize((1, 1), Image.BOX).getpixel((0, 0))
for x in range(205, 268):
    for y in range(36, 96):
        if sum(px[x, y]) > 120 or (x > 210 and y < 92): px[x, y] = dark
then = then.resize((1080, 1080), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
then.save(f'{OUT}/then.webp', 'WEBP', quality=88, method=6)

# NOW: the baker with the white suitcase cake (the same photo as the right half of 'Now' in their post), full resolution
now = Image.open(f'{SRC}/p080.jpg').convert('RGB')    # 1200 x 1600
w, h = now.size; top = int(h * .14)
now.crop((0, top, w, top + w)).save(f'{OUT}/now.webp', 'WEBP', quality=86, method=6)

# share image from the big pink cake
og = Image.open(f'{SRC}/p017.jpg').convert('RGB'); w, h = og.size; t = int(w * 630 / 1200); y0 = int(h * .18)
og.crop((0, y0, w, y0 + t)).resize((1200, 630), Image.LANCZOS).save(f'{OUT}/og.jpg', quality=88)
print('then/now/og done')
