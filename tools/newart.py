from PIL import Image, ImageDraw, ImageFont
import os, sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT_DIR, 'build', 'rx1jar', 'assets', 'rx1')
FONT = sys.argv[1] if len(sys.argv) > 1 else '/usr/share/fonts/noto/NotoSans-Bold.ttf'
TEAL = (14, 116, 144, 255)
CYAN = (6, 182, 212, 255)
DARK = (11, 18, 32, 255)
SLATE = (100, 116, 139, 255)
LIGHT = (247, 249, 251, 255)
BORDER = (215, 222, 230, 255)

def grad(w, h, c1, c2, vertical=True):
    im = Image.new('RGBA', (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            t = (y / max(1, h - 1)) if vertical else (x / max(1, w - 1))
            px[x, y] = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(4))
    return im

def grad_text(canvas, xy, text, font, c1, c2, vertical=True, anchor=None):
    mask = Image.new('L', canvas.size, 0)
    d = ImageDraw.Draw(mask)
    d.text(xy, text, font=font, fill=255, anchor=anchor)
    gradimg = grad(canvas.width, canvas.height, c1, c2, vertical)
    canvas.paste(gradimg, (0, 0), mask)

logo = Image.new('RGBA', (505, 128), (0, 0, 0, 0))
f = ImageFont.truetype(FONT, 118)
grad_text(logo, (252, 60), 'RX1', f, TEAL, CYAN, True, anchor='mm')
logo.save(f'{A}/rx1_128.png')

icon = Image.new('RGBA', (400, 400), (0, 0, 0, 0))
d = ImageDraw.Draw(icon)
d.rounded_rectangle((14, 14, 386, 386), radius=88, fill=LIGHT, outline=BORDER, width=5)
f1 = ImageFont.truetype(FONT, 150)
grad_text(icon, (200, 176), 'RX1', f1, TEAL, CYAN, True, anchor='mm')
d = ImageDraw.Draw(icon)
d.text((200, 290), 'C L I E N T', font=ImageFont.truetype(FONT, 34), fill=SLATE, anchor='mm')
icon.save(f'{A}/icon.png')

for i in range(1, 5):
    t = (i - 1) / 3
    im = grad(192, 133, TEAL, CYAN, vertical=(i % 2 == 0))
    d = ImageDraw.Draw(im)
    d.text((96, 66), 'RX1', font=ImageFont.truetype(FONT, 42), fill=(255, 255, 255, 255), anchor='mm')
    im.save(f'{A}/dancingtaco{i}.png')
print('images regenerated')
