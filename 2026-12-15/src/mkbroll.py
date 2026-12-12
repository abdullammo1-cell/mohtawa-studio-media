# generated warm bokeh "cafe lights" B-roll clip (no people) for the hook demo
import random
from PIL import Image, ImageDraw, ImageFilter
random.seed(24)
W,H=1440,2560; bg=(34,20,10); cols=[(255,170,80),(255,210,140),(230,130,60),(255,235,190)]
g=Image.new('RGB',(W,H)); d=ImageDraw.Draw(g)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(bg[k]*(1.7-t)) for k in range(3)))
im=g.convert('RGBA')
for n,rmin,rmax,blur,a in [(18,160,340,50,90),(34,50,150,14,140),(40,12,50,4,170)]:
    L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    for _ in range(n):
        r=random.randint(rmin,rmax); x=random.randint(-60,W+60); y=random.randint(-60,H+60); c=random.choice(cols)
        d.ellipse([x-r,y-r,x+r,y+r],fill=c+(a,))
    im=Image.alpha_composite(im,L.filter(ImageFilter.GaussianBlur(blur)))
im.convert('RGB').save('broll.jpg',quality=90)
