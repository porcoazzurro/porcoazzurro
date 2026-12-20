"""Azzurro Express — a procedural, looping pixel-art scene.
Requires Pillow. Run from any directory: python render_azzurro.py
No network, external images, or fonts.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import random
import math

W, H = 480, 180
FRAMES = 32
OUT = Path(__file__).resolve().parent
TAU = math.tau
rng = random.Random(61)
C = {
    "sky0":"#284b79","sky1":"#406f99","sky2":"#6295b2","sky3":"#8ab8c6",
    "sky4":"#b8d3cd","sky5":"#e6d2ae","sun":"#ffe8b3","sun2":"#fff1cf",
    "cloud0":"#d1c3c4","cloud1":"#c5d8da","cloud2":"#eae1cc","cloud3":"#fff0d5",
    "cloudShadow":"#91b4c6","far":"#638a9b","far2":"#518398","mid":"#39677e",
    "mid2":"#397b8a","green":"#4b8d89","green2":"#76a89b","rock":"#325568",
    "sea0":"#7cb4bd","sea1":"#5a9eae","sea2":"#3d859f","sea3":"#256b89",
    "sea4":"#185773","sea5":"#10445f","wave":"#92d1cf","wave2":"#4d9eb1",
    "foam":"#d5e2cc","gold":"#e8ce91","dark":"#102d47","black":"#0c2034",
    "rail":"#426272","rail2":"#7798a2","bridge":"#1c4057","bridgeLit":"#315b70",
    "train0":"#113b58","train1":"#195d82","train2":"#278fba","train3":"#3db8d3",
    "train4":"#82dbdf","trim":"#b8e0cf","window":"#153b51","window2":"#386b80",
    "lamp":"#fff2bd","lamp2":"#e6b775","copper":"#ab785d","wheel":"#1f4a65",
    "white":"#f2e4c8","soot":"#6f9bac"
}

def col(k): return C.get(k, k)
def rect(d, xy, color): d.rectangle(xy, fill=col(color))
def line(d, pts, color, width=1): d.line(pts, fill=col(color), width=width)
def poly(d, pts, color): d.polygon(pts, fill=col(color))
def ellipse(d, xy, color): d.ellipse(xy, fill=col(color))

# Fixed scattered details, reused every frame for a stable, non-flickering sky.
stars = [(rng.randrange(W),rng.randrange(3,34)) for _ in range(12)]
ripples = []
for i in range(210):
    y=rng.randrange(90,180); x=rng.randrange(W)
    span=rng.randrange(2, 10 if y<113 else 23)
    ripples.append((x,y,span,rng.random()*TAU,rng.choice(["sea1","sea2","sea3","wave2","wave"])))
sparkles=[(rng.randint(-37,37),rng.randint(86,140),rng.random()*TAU,rng.randint(2,11)) for _ in range(78)]

def draw_sky(d,t):
    # Intentional flat color steps evoke hand-placed pixel clusters.
    bands=[(0,8,"sky0"),(9,24,"sky1"),(25,45,"sky2"),(46,65,"sky3"),(66,79,"sky4"),(80,91,"sky5")]
    for y0,y1,c in bands: rect(d,(0,y0,W,y1),c)
    for x,y in stars:
        if y<17: rect(d,(x,y,x,y),"sky3")
    # Solar disk and atmospheric bloom, partially lost in the maritime haze.
    ellipse(d,(344,24,410,90),"sky4")
    ellipse(d,(349,28,405,84),"sun")
    ellipse(d,(356,30,399,72),"sun2")

def cloud(d,x,y,scale=1.0,flip=False):
    # Layered clusters rather than uniform repeated ellipse rows.
    def point(px,py):
        return (round(x+(-px if flip else px)*scale),round(y+py*scale))
    profile=[(-8,16),(-5,10),(3,7),(8,7),(11,2),(19,-2),(29,-2),(35,2),
             (40,0),(48,2),(56,7),(59,12),(68,11),(76,15),(88,16),(94,20),
             (85,24),(67,26),(41,27),(21,25),(3,24),(-11,21)]
    poly(d,[point(a,b) for a,b in profile],"cloudShadow")
    p2=[(-8,15),(-3,9),(6,7),(10,7),(12,2),(20,-1),(29,-1),(35,3),(41,1),
        (49,3),(55,9),(58,13),(68,12),(76,16),(87,17),(93,20),(79,21),(67,20),
        (58,21),(40,20),(29,18),(16,20),(4,18),(-7,19)]
    poly(d,[point(a,b) for a,b in p2],"cloud1")
    p3=[(-4,14),(4,9),(12,9),(17,3),(25,1),(32,3),(35,7),(41,5),(49,8),
        (52,13),(45,12),(38,11),(32,13),(24,10),(17,12),(8,12),(2,15)]
    poly(d,[point(a,b) for a,b in p3],"cloud3")
    poly(d,[point(a,b) for a,b in [(58,14),(66,13),(74,17),(85,18),(76,19),(66,17)]],"cloud2")

def draw_clouds(d,t):
    drift=round(2*math.sin(TAU*t))
    cloud(d,20+drift,14,1.35)
    cloud(d,132+drift,46,.62)
    cloud(d,256-drift,9,.95)
    cloud(d,445+drift,22,.90,True)
    # Wisps and long high-altitude vapor trails.
    for x,y,l in [(171,17,29),(190,20,36),(4,65,54),(266,58,51),(424,63,44)]:
        line(d,[(x+drift,y),(x+l+drift,y)],"cloud1")
        line(d,[(x+5+drift,y+1),(x+l-8+drift,y+1)],"sky4")

def draw_islands(d,t):
    # A chain of distant islands sentinels the horizon.
    drift=round(math.sin(TAU*t))
    poly(d,[(0,86),(13,79),(22,76),(35,68),(43,73),(52,70),(63,77),(78,79),(96,89),(0,93)],"far")
    poly(d,[(90,92),(118,83),(129,79),(142,66),(153,70),(160,59),(171,65),(181,76),
            (194,81),(209,89),(224,92)],"far")
    poly(d,[(119,89),(142,73),(154,75),(161,63),(161,75),(170,69),(180,79),(190,82),(207,90)],"far2")
    poly(d,[(236,91),(260,85),(276,76),(288,77),(301,72),(319,82),(341,89),(356,92)],"far")
    poly(d,[(0,97),(0,81),(10,76),(22,80),(38,76),(54,85),(77,89),(94,97)],"mid")
    poly(d,[(0,85),(9,78),(22,82),(37,78),(54,87),(40,86),(29,88),(12,85)],"green")
    poly(d,[(411+drift,91),(428+drift,80),(439+drift,73),(448+drift,78),(466+drift,78),(479,87),(479,96)],"mid")
    poly(d,[(424+drift,85),(439+drift,75),(450+drift,80),(462+drift,80),(477,87),(456+drift,85)],"green")
    # A tiny, uninhabited coastal beacon.
    rect(d,(442+drift,69,445+drift,80),"white")
    poly(d,[(441+drift,69),(443+drift,66),(447+drift,69)],"copper")
    rect(d,(443+drift,71,444+drift,72),"lamp")

def draw_water(d,t):
    for y0,y1,c in [(92,100,"sea0"),(101,110,"sea1"),(111,123,"sea2"),(124,143,"sea3"),
                     (144,166,"sea4"),(167,179,"sea5")]:
        rect(d,(0,y0,W,y1),c)
    for x,y,span,phase,c in ripples:
        dx=int(3*math.sin(TAU*t+phase)*(1+(y-90)/45))
        xx=(x+dx)%W
        if y<104: c="sea1" if c in ("wave","sea1") else "sea2"
        line(d,[(xx,y),(min(W-1,xx+span),y)],c)
    for x,y,p,l in sparkles:
        spread=1+(y-85)/65
        xx=377+int(x*spread+3*math.sin(TAU*t+p))
        if math.sin(TAU*t+p)>.0:
            line(d,[(xx,y),(xx+l,y)],"gold" if y<113 else "wave")
    line(d,[(0,95),(104,95)],"sea1")
    line(d,[(413,96),(479,96)],"sea1")

def gull(d,x,y,phase):
    f=math.sin(phase)
    if f>0.25:
        line(d,[(x-5,y-3),(x-2,y-1),(x,y),(x+2,y-1),(x+5,y-3)],"white")
    elif f<-.25:
        line(d,[(x-5,y+2),(x-2,y+1),(x,y),(x+2,y+1),(x+5,y+2)],"white")
    else:
        line(d,[(x-5,y),(x,y+1),(x+5,y)],"white")

def draw_bridge(d,t):
    # The bridge and sleepers move at different speeds; the camera tracks the train.
    shift=round(72*t)
    for start in range(-72, W+72,72):
        x=start-shift
        # Concrete supports and diagonal brackets run below the impossible rail.
        poly(d,[(x+11,150),(x+61,150),(x+49,156),(x+43,164),(x+43,179),
                (x+29,179),(x+29,164),(x+23,156)],"bridge")
        poly(d,[(x+11,150),(x+25,153),(x+33,162),(x+33,179),(x+29,179),(x+29,164),
                (x+23,156)],"bridgeLit")
        line(d,[(x+43,164),(x+43,179)],"dark")
        line(d,[(x+24,178),(x+49,178)],"sea3")
    rect(d,(0,147,W,151),"bridge")
    line(d,[(0,147),(W,147)],"rail2")
    line(d,[(0,149),(W,149)],"rail")
    line(d,[(0,151),(W,151)],"dark")
    for xx in range(-12,W+12,12):
        x=xx-round(48*t)%12
        rect(d,(x,144,x+7,146),"dark")
        line(d,[(x,144),(x+7,144)],"rail2")
    line(d,[(0,142),(W,142)],"rail2")
    line(d,[(0,143),(W,143)],"dark")

def wheel(d,x,y,t,r=5):
    ellipse(d,(x-r,y-r,x+r,y+r),"black")
    ellipse(d,(x-r+1,y-r+1,x+r-1,y+r-1),"wheel")
    for phase in (0,TAU/3,2*TAU/3):
        a=TAU*t*2+phase
        line(d,[(x,y),(x+round((r-2)*math.cos(a)),y+round((r-2)*math.sin(a)))],"rail2")
    rect(d,(x-1,y-1,x+1,y+1),"train4")

def coach(d,x,w,t):
    y=111
    poly(d,[(x,y+5),(x+5,y),(x+w-6,y),(x+w,y+5),(x+w,y+23),(x+w-4,y+27),
            (x+4,y+27),(x,y+23)],"train1")
    rect(d,(x+3,y+7,x+w-3,y+21),"train2")
    rect(d,(x+5,y+1,x+w-6,y+3),"train4")
    rect(d,(x+3,y+4,x+w-3,y+6),"train3")
    line(d,[(x+2,y+23),(x+w-2,y+23)],"trim")
    line(d,[(x+3,y+25),(x+w-3,y+25)],"train0")
    for xx in range(x+9,x+w-11,14):
        rect(d,(xx,y+8,xx+10,y+18),"train0")
        rect(d,(xx+1,y+9,xx+9,y+17),"window")
        rect(d,(xx+1,y+9,xx+4,y+16),"lamp2")
        line(d,[(xx+2,y+10),(xx+7,y+10)],"lamp")
        line(d,[(xx+1,y+17),(xx+9,y+17)],"window2")
        line(d,[(xx+10,y+8),(xx+10,y+18)],"train4")
    rect(d,(x+w-7,y+7,x+w-4,y+21),"train0")
    rect(d,(x+w-6,y+9,x+w-5,y+15),"window2")
    for xx in (x+13,x+w-13): wheel(d,xx,138,t,4)

def engine(d,x,t):
    # Aerodynamic 1930s-inspired electric express, original design.
    # Chassis and bogies.
    poly(d,[(x,134),(x+100,134),(x+108,138),(x+100,140),(x+4,140)],"train0")
    for xx in (x+13,x+33,x+72,x+92): wheel(d,xx,138,t,5)
    # Teardrop nose and raised cab with deep navy lower shell.
    silhouette=[(x,113),(x+4,108),(x+47,108),(x+54,104),(x+75,104),(x+85,109),
                (x+93,115),(x+102,122),(x+111,128),(x+113,134),(x+108,138),(x+2,137),(x,133)]
    poly(d,silhouette,"train0")
    poly(d,[(x+1,113),(x+5,109),(x+47,109),(x+55,105),(x+75,105),(x+85,111),(x+94,117),
            (x+105,125),(x+112,133),(x+107,135),(x+2,135)],"train2")
    poly(d,[(x+4,113),(x+47,113),(x+56,108),(x+75,108),(x+86,114),(x+98,123),
            (x+105,129),(x+100,128),(x+87,121),(x+80,116),(x+57,115),(x+4,116)],"train3")
    line(d,[(x+6,109),(x+47,109),(x+55,105),(x+74,105),(x+82,109)],"train4")
    line(d,[(x+4,129),(x+108,129)],"trim",2)
    line(d,[(x+4,131),(x+107,131)],"train0")
    # Cab windows, with reflected sea and illuminated brass edges.
    poly(d,[(x+58,110),(x+75,110),(x+84,116),(x+84,122),(x+58,122)],"train0")
    poly(d,[(x+60,112),(x+68,112),(x+68,120),(x+60,120)],"window2")
    poly(d,[(x+70,112),(x+75,112),(x+82,116),(x+82,120),(x+70,120)],"window")
    line(d,[(x+60,112),(x+66,112)],"train4")
    # Vents and subtle paneling.
    rect(d,(x+6,117,x+42,124),"train1")
    for xx in range(x+9,x+41,4): line(d,[(xx,118),(xx,123)],"train0")
    rect(d,(x+46,116,x+54,125),"train0")
    rect(d,(x+48,118,x+52,121),"window2")
    line(d,[(x+54,126),(x+54,134)],"train1")
    line(d,[(x+88,124),(x+88,128)],"train1")
    # Nose chrome headlamp and tiny red rear marker.
    rect(d,(x+105,127,x+109,129),"copper")
    rect(d,(x+106,127,x+109,128),"lamp")
    rect(d,(x+1,122,x+3,124),"copper")
    # Double decorative side stripe.
    line(d,[(x+6,133),(x+100,133)],"train3")
    line(d,[(x+9,134),(x+97,134)],"train1")

def frame(i):
    t=i/FRAMES
    im=Image.new("RGB",(W,H),col("sky0")); d=ImageDraw.Draw(im)
    draw_sky(d,t); draw_clouds(d,t); draw_islands(d,t); draw_water(d,t)
    # Subtle wind and flying gulls, keeping the loop smooth.
    for gx,gy,offset in [(270,42,0),(283,38,.4),(293,45,.7),(199,60,1.2)]:
        gull(d,gx+round(5*math.sin(TAU*t+offset)),gy+round(2*math.sin(TAU*t+offset)),TAU*t*2+offset)
    draw_bridge(d,t)
    # Couplers, coach bodies and the streamlined engine.
    shake=round(math.sin(TAU*t*2))
    rect(d,(102+shake,133,110+shake,136),"black")
    rect(d,(194+shake,133,202+shake,136),"black")
    rect(d,(286+shake,133,294+shake,136),"black")
    coach(d,18+shake,86,t); coach(d,110+shake,86,t); coach(d,202+shake,86,t)
    engine(d,294+shake,t)
    # Foreground sea mist: small bright wavelets scatter beneath the bridge.
    for x in range(-36,W+36,36):
        xx=x-round(72*t)%36
        line(d,[(xx,176),(xx+6,176),(xx+8,175),(xx+14,175)],"wave2")
    return im

def main():
    images=[frame(i) for i in range(FRAMES)]
    # A single global palette (the artwork uses a small fixed palette), preventing color flicker.
    palette=Image.new("P",(1,1)); colors=[tuple(bytes.fromhex(v[1:])) for v in dict.fromkeys(C.values())]
    palette.putpalette([c for rgb in colors for c in rgb]+[0]*(768-len(colors)*3))
    images=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in images]
    # Nearest-neighbor scale preserves the pixel art at desktop profile widths.
    images=[im.resize((960,360),Image.Resampling.NEAREST) for im in images]
    images[0].save(OUT/"azzurro-express.gif",save_all=True,append_images=images[1:],
                   duration=100,loop=0,optimize=True,disposal=1)

if __name__ == "__main__":
    main()
