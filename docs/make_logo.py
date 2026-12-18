"""Draws the Cess Cakes and Pastries logo: a hand-drawn tiered cake with a heart on top,
'Cess' in a connected script, and CAKES & PASTRIES in spaced capitals between two rules.
Style follows the reference banner the owner supplied; the lettering is Cess's own name.
Fonts (SIL Open Font License, github.com/google/fonts): Dancing Script, Outfit."""
from PIL import Image, ImageDraw, ImageFont
import math
F = 'src/fonts/'
PINK = (216, 38, 100)
S = 3                                   # supersample
W, H = 1000 * S, 1100 * S
m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
STROKE = 10 * S

def bez(p0, p1, p2, p3, n=60):
    return [tuple((1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t**2*c + t**3*e for a, b, c, e in zip(p0, p1, p2, p3))
            for t in (i / n for i in range(n + 1))]
def stroke(pts, w=STROKE):
    """A round brush stamped every pixel along the path: smooth edges at any curve."""
    pts = [(x * S, y * S) for x, y in pts]; r = w / 2
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0)))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n; y = y0 + (y1 - y0) * i / n
            d.ellipse([x - r, y - r, x + r, y + r], fill=255)

# ---- the cake (units = final pixels; icon centred on x=500) ----
CX = 500
def tier(L, R, top, bot, lean=0):
    # back edge of the top, a soft arc
    stroke(bez((L, top + 10), (L + 30, top - 14), (R - 40, top - 16), (R - 4, top + 2)))
    # the ribbon across the front: an S-wave from the left down and back up to the right
    stroke(bez((L, top + 10), (L + (R - L) * .35, top + 44), (L + (R - L) * .62, top - 6), (R - 4, top + 2)))
    # left side
    stroke(bez((L, top + 10), (L - 3, top + 40), (L - 2, bot - 26), (L + lean, bot)))
    # right side, rounded at the top corner
    stroke(bez((R - 4, top + 2), (R + 8, top + 10), (R + 4, bot - 30), (R + 2, bot)))

tier(CX - 150, CX + 150, 222, 330, 2)          # bottom
tier(CX - 104, CX + 92, 140, 238)               # middle
tier(CX - 64, CX + 48, 70, 156)                 # top
# base plate swoosh, running out past the right like a flourish
stroke(bez((CX - 190, 322), (CX - 60, 346), (CX + 120, 330), (CX + 232, 360)))
# heart on top (outline)
hx, hy, k = CX - 8, 34, 1.35
heart = []
for i in range(121):
    t = i / 120 * 2 * math.pi
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    heart.append((hx + x * k, hy - y * k))
stroke(heart, int(STROKE * .9))

# ---- lettering ----
def font(file, size, wght):
    f = ImageFont.truetype(F + file, size * S); f.set_variation_by_axes([wght]); return f
cess = font('DancingScript.ttf', 300, 700)
l, t, r, b = d.textbbox((0, 0), 'Cess', font=cess)
d.text(((W - (r - l)) / 2 - l, 368 * S - t), 'Cess', font=cess, fill=255)
cess_bottom = 368 * S + (b - t)

mark_mask = m.copy()                     # cake + 'Cess' only, for the particle hero
caps = font('Outfit.ttf', 54, 500); TRACK = 54 * S * .16
word = 'CAKES & PASTRIES'
widths = [d.textlength(ch, font=caps) for ch in word]
total = sum(widths) + TRACK * (len(word) - 1)
x = (W - total) / 2; y = cess_bottom + 40 * S
_, ct, _, cb = d.textbbox((0, 0), 'CAKES', font=caps)
for ch, w in zip(word, widths):
    d.text((x, y - ct), ch, font=caps, fill=255); x += w + TRACK
mid = y + (cb - ct) / 2
for sgn in (-1, 1):
    inner = (W - total) / 2 - 30 * S if sgn < 0 else (W + total) / 2 + 30 * S
    d.line([(inner, mid), (inner + sgn * 84 * S, mid)], fill=255, width=6 * S)

# ---- crop, downsample, colour ----
bb = m.getbbox(); pad = 10 * S
m = m.crop((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad))
m = m.resize((m.width // S, m.height // S), Image.LANCZOS)
out = Image.new('RGBA', m.size, PINK + (0,)); out.putalpha(m)
out.save('assets/img/cess-logo.png', optimize=True)
print('logo', out.size)
mk = mark_mask.crop(mark_mask.getbbox()); mk = mk.resize((mk.width // S, mk.height // S), Image.LANCZOS)
mark = Image.new('RGBA', mk.size, PINK + (0,)); mark.putalpha(mk); mark.save('assets/img/cess-mark.png', optimize=True)
print('mark', mark.size)

# favicon + touch icon: the cake drawing on its own, on the site's plum
icon = out.crop((0, 0, out.width, int(out.height * .5)))
icon = icon.crop(icon.getbbox())
sq = Image.new('RGBA', (512, 512), (23, 10, 16, 255))
ic = icon.copy(); ic.thumbnail((380, 380), Image.LANCZOS); sq.alpha_composite(ic, ((512 - ic.width) // 2, (512 - ic.height) // 2))
sq.resize((180, 180), Image.LANCZOS).save('assets/img/favicon.png')
sq.save('favicon.ico', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
print('icons done')
