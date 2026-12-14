import os, math
from PIL import Image, ImageDraw, ImageFilter

os.makedirs("assets", exist_ok=True)
W, H = 1200, 600
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(13 + (7 - 13) * t); g = int(20 + (11 - 20) * t); b = int(40 + (20 - 40) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
cols = [(255, 196, 60), (255, 90, 90), (110, 220, 120), (90, 160, 255)]
xs = list(range(40, W, 80))
wire = [(x, 26 + int(10 * math.sin(x / 90.0))) for x in xs]
d.line(wire, fill=(70, 60, 45), width=3)
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for i, (x, y) in enumerate(wire):
    c = cols[i % 4]
    gd.ellipse([x - 26, y - 26, x + 26, y + 26], fill=c + (70,))
    gd.ellipse([x - 13, y - 13, x + 13, y + 13], fill=c + (160,))
glow = glow.filter(ImageFilter.GaussianBlur(6))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)
for i, (x, y) in enumerate(wire):
    c = cols[i % 4]
    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=c)
    d.ellipse([x - 4, y - 5, x + 2, y + 1], fill=(255, 255, 255))

def flake(dr, cx, cy, r, al):
    for k in range(6):
        a = math.pi / 3 * k
        dr.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], fill=(255, 255, 255, al), width=2)

fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
fd = ImageDraw.Draw(fl)
for cx, cy, r, al in [(180,120,14,150),(420,90,9,120),(640,150,16,160),(860,110,10,130),(1050,170,12,140),(300,220,8,90),(760,240,9,90),(980,300,8,70),(150,320,8,70),(560,320,7,60)]:
    flake(fd, cx, cy, r, al)
fl = fl.filter(ImageFilter.GaussianBlur(0.6))
img = Image.alpha_composite(img.convert("RGBA"), fl).convert("RGB")
bo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(bo)
for cx, cy, r in [(30,340,40),(60,430,26),(1170,320,36),(1150,470,30),(20,520,22),(1180,560,24)]:
    bd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 190, 110, 60))
bo = bo.filter(ImageFilter.GaussianBlur(18))
img = Image.alpha_composite(img.convert("RGBA"), bo).convert("RGB")
img.save("assets/festive.png", optimize=True)
print("festive ok")
