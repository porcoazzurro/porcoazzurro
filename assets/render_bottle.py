"""A small procedurally animated message in a bottle for the island README."""
from pathlib import Path
import math
import random
from PIL import Image, ImageDraw

W, H, N = 220, 76, 24
ROOT = Path(__file__).resolve().parent
rng = random.Random(77)
waves = [(rng.randrange(W), rng.randrange(5,H-2), rng.randrange(3,24), rng.random()*math.tau)
         for _ in range(100)]
def sprite():
    im=Image.new("RGBA",(88,44),(0,0,0,0))
    d=ImageDraw.Draw(im)
    # Glass silhouette, rolled note, cork.
    d.rounded_rectangle((8,9,61,34),radius=8,fill="#113a4e",outline="#74d6d7",width=2)
    d.polygon([(57,10),(66,15),(75,15),(75,27),(66,27),(57,33)],fill="#215c70",outline="#74d6d7",width=2)
    d.rounded_rectangle((69,15,76,27),radius=2,fill="#90e2dd",outline="#d1edd2")
    d.rounded_rectangle((76,17,83,25),radius=2,fill="#c38f61",outline="#e6bd85")
    d.line([(80,18),(80,24)],fill="#885a4c")
    d.rounded_rectangle((15,14,56,29),radius=6,fill="#246a74")
    d.rounded_rectangle((21,16,50,27),radius=3,fill="#e9d3a1",outline="#aead89")
    d.line([(26,16),(26,26)],fill="#ad966c",width=2)
    d.line([(33,19),(45,19)],fill="#b49169")
    d.line([(33,22),(42,22)],fill="#b49169")
    d.line([(16,12),(50,12)],fill="#b7f1db",width=2)
    d.line([(11,17),(11,24)],fill="#6fbabb")
    d.line([(17,32),(52,32)],fill="#2c91a2")
    d.point((54,13),fill="white")
    return im

BOTTLE=sprite()
def frame(i):
    t=i/N
    im=Image.new("RGB",(W,H),"#10394f");d=ImageDraw.Draw(im)
    for y in range(H):
        c=("#123f57" if y<18 else "#124a61" if y<38 else "#17566b" if y<57 else "#103f55")
        d.line([(0,y),(W,y)],fill=c)
    for x,y,w,p in waves:
        shift=round(math.sin(math.tau*t+p)*4)
        xx=(x+shift)%W
        c=("#286c80" if y<34 else "#2d7687") if math.sin(p+math.tau*t)<.5 else "#3b8997"
        d.line([(xx,y),(min(xx+w,W-1),y)],fill=c)
    # Elliptical water ripples expand beneath the floating bottle.
    for j in range(3):
        p=(t+j/3)%1
        r=round(13+p*54)
        y=round(43+math.sin(math.tau*t)*2)
        c=("#66b6ba" if p<.45 else "#367e91" if p<.8 else "#24677c")
        d.arc((110-r,y-r//5,110+r,y+r//5),0,180,fill=c)
    bob=round(3*math.sin(math.tau*t))
    angle=round(-17+6*math.sin(math.tau*t))
    b=BOTTLE.rotate(angle,expand=True,resample=Image.Resampling.NEAREST)
    im.paste(b,((W-b.width)//2,10+bob),b)
    d=ImageDraw.Draw(im)
    for j in range(5):
        x=57+j*24+round(3*math.cos(math.tau*t+j)); y=57+(j%3)*4
        if math.cos(math.tau*t+j)>0.2:
            d.line([(x,y),(x+5,y)],fill="#95d1c9")
    return im.resize((440,152),Image.Resampling.NEAREST)
images=[frame(i) for i in range(N)]
images[0].save(ROOT/"bottle.gif",save_all=True,append_images=images[1:],duration=135,loop=0,optimize=True,disposal=1)
