"""Overlay helpers: draw at 1080x1920 for sharp edges, save at the preview size. White text with a soft dark shadow."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = 'C:/Windows/Fonts/'
def canvas(): return Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
def shadowed(draw_fn, blur=5, alpha=170, off=(2, 3)):
    """draw_fn(ImageDraw, fill, dx, dy) draws the text; returns a layer with a blurred dark shadow under the white text."""
    sh = canvas(); d = ImageDraw.Draw(sh); draw_fn(d, (0, 0, 0, alpha), off[0], off[1]); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    tx = canvas(); d = ImageDraw.Draw(tx); draw_fn(d, (255, 255, 255, 255), 0, 0)
    return Image.alpha_composite(sh, tx)
def save(im, path, w=540):
    im.resize((w, int(1920 * w / 1080)), Image.LANCZOS).save(path)
def fit(fontpath, text_lines, maxw, size):
    f = ImageFont.truetype(fontpath, size)
    while max(f.getlength(l) for l in text_lines) > maxw and size > 10:
        size -= 1; f = ImageFont.truetype(fontpath, size)
    return f
