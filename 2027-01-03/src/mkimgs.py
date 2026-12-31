# 4 generated bokeh photos (no people) for the slideshow demo
import random
from PIL import Image, ImageDraw, ImageFilter
P=[((40,22,12),[(255,170,80),(255,210,140),(220,120,50)]),
   ((8,28,36),[(80,220,210),(140,240,230),(40,160,190)]),
   ((26,14,40),[(190,120,255),(255,140,220),(130,100,240)]),
   ((36,30,10),[(255,220,90),(255,240,170),(240,180,60)])]
for i,(bg,cols) in enumerate(P,1):
    random.seed(i*17+43)
    W,H=1080,1920; im=Image.new('RGB',(W,H),bg)
    g=Image.new('RGB',(W,H)); d=ImageDraw.Draw(g)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(bg[k]*(1.6-t)) for k in range(3)))
    im=g
    for layer,(n,rmin,rmax,blur,a) in enumerate([(14,120,260,40,90),(26,40,120,12,140),(30,10,40,3,170)]):
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        for _ in range(n):
            r=random.randint(rmin,rmax); x=random.randint(-50,W+50); y=random.randint(-50,H+50); c=random.choice(cols)
            d.ellipse([x-r,y-r,x+r,y+r],fill=c+(a,))
        L=L.filter(ImageFilter.GaussianBlur(blur)); im=Image.alpha_composite(im.convert('RGBA'),L)
    im.convert('RGB').save(f'img{i}.jpg',quality=88)
