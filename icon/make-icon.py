#!/usr/bin/env python3
"""Renders the Rattil launcher icon at 512x512 from the app's own vector drawable.

Geometry is taken verbatim from app/src/main/res/drawable/ic_launcher.xml
(108x108 viewport):
  - background: the full square, fill #14532D
  - crescent: one path, fill #FFFFFF, fillType evenOdd, two circles:
        outer: centre (54,54) radius 28
        inner: centre (63,54) radius 22   (cut out by the even-odd rule)
No image was traced or imported: the shape is these two circles.
"""
from PIL import Image, ImageDraw

S = 512
scale = S / 108.0
SS = 4                      # supersampling for smooth edges
img = Image.new("RGB", (S*SS, S*SS), "#14532D")
d = ImageDraw.Draw(img)

def circle(cx, cy, r, fill):
    box = [ (cx-r)*scale*SS, (cy-r)*scale*SS, (cx+r)*scale*SS, (cy+r)*scale*SS ]
    d.ellipse(box, fill=fill)

circle(54, 54, 28, "#FFFFFF")   # outer circle
circle(63, 54, 22, "#14532D")   # inner circle, cut out (even-odd)
img = img.resize((S, S), Image.LANCZOS)
img.save("icon-512.png")
print("wrote icon-512.png", img.size)
