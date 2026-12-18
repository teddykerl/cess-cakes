"""Downloads the chosen Facebook photos (docs/picks-compact.json) and makes web versions.
Output: src/fb/pNNN.jpg (original), assets/img/pNNN.webp (max 1600px), assets/img/pNNN-sm.webp (max 720px)."""
import json, os, time, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = 'https://scontent.fmlw1-2.fna.fbcdn.net/v/t39.30808-6/'
def decode(s):
    return (s.replace('~P', P).replace('~M', '_nc_map=urlgen_bucketless&ccb=1-7&')
             .replace('~H', '&_nc_ht=scontent.fmlw1-2.fna').replace('~Z', '&_nc_zt=23'))

rows = json.load(open(os.path.join(ROOT, 'docs', 'picks-compact.json'), encoding='utf-8'))
picks = [{'name': f'p{i:03d}', 'w': w, 'h': h, 'url': decode(s)} for i, w, h, s in rows]
json.dump(picks, open(os.path.join(ROOT, 'docs', 'picks.json'), 'w', encoding='utf-8'), indent=1)

ok, bad = 0, []
for p in picks:
    raw = os.path.join(ROOT, 'src', 'fb', p['name'] + '.jpg')
    if not os.path.exists(raw):
        try:
            req = urllib.request.Request(p['url'], headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=30) as r, open(raw, 'wb') as f:
                f.write(r.read())
            time.sleep(.15)
        except Exception as e:
            bad.append((p['name'], str(e))); continue
    im = Image.open(raw).convert('RGB')
    if im.size != (p['w'], p['h']):
        bad.append((p['name'], f'size {im.size} != {(p["w"], p["h"])}'))
    for suffix, cap, q in (('', 1600, 80), ('-sm', 720, 76)):
        c = im.copy(); c.thumbnail((cap, cap), Image.LANCZOS)
        c.save(os.path.join(ROOT, 'assets', 'img', p['name'] + suffix + '.webp'), 'WEBP', quality=q, method=6)
    ok += 1
print(f'done: {ok} ok, {len(bad)} problems')
for b in bad: print('PROBLEM', *b)
