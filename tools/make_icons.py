"""アプリのアイコン（icons/*.png）を作る。python tools/make_icons.py"""
import math, os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), '..', 'icons')
S = 4  # なめらかにするため大きく描いて縮める

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def draw(size, maskable):
    n = size * S
    img = Image.new('RGB', (n, n))
    px = img.load()
    c0, c1, c2 = (255, 253, 249), (253, 242, 228), (248, 222, 201)
    for y in range(n):
        for x in range(n):
            t = (x + y) / (2 * n)
            px[x, y] = lerp(c0, c1, t / 0.55) if t < 0.55 else lerp(c1, c2, (t - 0.55) / 0.45)
    d = ImageDraw.Draw(img)
    cx = cy = n / 2
    k = 0.8 if maskable else 1.0  # maskable は端が切られるので小さめ
    ring = 152 / 512 * n * k
    d.ellipse([cx - ring, cy - ring, cx + ring, cy + ring], outline=(225, 175, 130), width=max(2, int(3 / 512 * n)))
    outer, inner = 114 / 512 * n * k, 30 / 512 * n * k
    pts = []
    for i in range(8):
        r = outer if i % 2 == 0 else inner
        a = i * math.pi / 4 - math.pi / 2
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    d.polygon(pts, fill=(229, 141, 118))
    inner_pts = [((x - cx) * 0.55 + cx, (y - cy) * 0.55 + cy - 0.01 * n) for x, y in pts]
    d.polygon(inner_pts, fill=(242, 170, 140))
    dot = 8 / 512 * n * k
    for (dx, dy), col in zip([(0, -1), (1, 0), (0, 1), (-1, 0)], [(229, 141, 118), (116, 186, 152), (122, 168, 216), (217, 173, 88)]):
        x, y = cx + dx * ring, cy + dy * ring
        d.ellipse([x - dot, y - dot, x + dot, y + dot], fill=col)
    return img.resize((size, size), Image.LANCZOS)

os.makedirs(OUT, exist_ok=True)
draw(192, False).save(os.path.join(OUT, 'icon-192.png'))
draw(512, False).save(os.path.join(OUT, 'icon-512.png'))
draw(512, True).save(os.path.join(OUT, 'maskable-512.png'))
draw(180, False).save(os.path.join(OUT, 'apple-touch-icon.png'))
print('icons ok')
