#!/usr/bin/env python3
from PIL import Image, ImageDraw
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SIZES = [16, 32, 48, 128]

def draw_shield(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    w, h = size, size
    # Shield outline points (scaled)
    pts = [
        (w*0.5, h*0.04),
        (w*0.92, h*0.20),
        (w*0.92, h*0.52),
        (w*0.5, h*0.97),
        (w*0.08, h*0.52),
        (w*0.08, h*0.20),
    ]
    d.polygon(pts, fill=(30, 136, 90, 255))
    inset = [
        (w*0.5, h*0.14),
        (w*0.82, h*0.27),
        (w*0.82, h*0.50),
        (w*0.5, h*0.88),
        (w*0.18, h*0.50),
        (w*0.18, h*0.27),
    ]
    d.polygon(inset, fill=(40, 180, 120, 255))
    # "S" letter, simple block strokes to avoid font dependency issues
    if size >= 32:
        cx, cy = w*0.5, h*0.5
        r = w*0.16
        d.ellipse([cx-r, cy-r*1.7, cx+r, cy-r*0.3], outline=(255,255,255,255), width=max(2,size//16))
    for s in [(w*0.30,h*0.60,w*0.70,h*0.66)]:
        pass
    return img

for s in SIZES:
    for target in ["chrome-edge", "firefox"]:
        path = os.path.join(BASE, target, "icons", f"icon{s}.png")
        draw_shield(s).save(path)
        print("wrote", path)
