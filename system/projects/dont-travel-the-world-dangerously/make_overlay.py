"""Ref DfccnO_NWpj measured: hook = 3 centred lines, pitch ~60 px, block centre y .42H, white semibold with soft shadow, MOST DANGEROUS heavier;
captions 'dangerously ___' small (~32 px) centred at y .534H, white, soft shadow."""
import sys; sys.path.insert(0, 'C:/Users/taldo/Downloads/videos to edit/system/projects/_songreel')
from ovl import *
SB, B = F + 'seguisb.ttf', F + 'segoeuib.ttf'
# hook: (text, bold?) tokens per line
LINES = [[("Don't travel the world.", 0)], [("It's one of the ", 0), ('MOST DANGEROUS', 1)], [('things you can do', 0)]]
fs = 46
fn = [ImageFont.truetype(SB, fs), ImageFont.truetype(B, fs)]
def w(line): return sum(fn[b].getlength(t) for t, b in line)
while max(w(l) for l in LINES) > 700 and fs > 20:
    fs -= 1; fn = [ImageFont.truetype(SB, fs), ImageFont.truetype(B, fs)]
def hook(d, fill, dx, dy):
    for i, line in enumerate(LINES):
        x = (1080 - w(line)) / 2 + dx
        for t, b in line:
            d.text((x, 0.42 * 1920 - 60 + i * 60 - fs * .62 + dy), t, font=fn[b], fill=fill); x += fn[b].getlength(t)
_h = shadowed(hook, blur=6, alpha=190); save(_h, 'hook.png'); save(_h, 'hook1080.png', 1080)
cf = ImageFont.truetype(SB, 32)
for word in ['welcoming', 'generous', 'hospitable', 'kind', 'helpful', 'friendly', 'caring', 'giving']:
    t = 'dangerously ' + word
    def cap(d, fill, dx, dy, t=t): d.text(((1080 - cf.getlength(t)) / 2 + dx, 0.534 * 1920 - 20 + dy), t, font=cf, fill=fill)
    _c = shadowed(cap, blur=4, alpha=170); save(_c, f'cap_{word}.png'); save(_c, f'cap_{word}1080.png', 1080)
print('hook font', fs)
