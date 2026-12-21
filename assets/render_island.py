"""Isola Azzurra: original procedural pixel art, day and night.
Run with Python + Pillow. No external assets, network, or fonts.
"""
from pathlib import Path
from PIL import Image, ImageDraw
from random import Random
import math

W,H=400,184
OUT=Path(__file__).resolve().parent

DAY=dict(sky=['#4786bc','#63a3ce','#83bcd8','#a9d5de','#d5e5dd'],
         cloud=['#aac6d0','#d6e2df','#f3ecd8'],far='#6d9bac',mount='#497e91',
         water=['#70b8c7','#409fb8','#2786ac','#1c7197','#175e83','#124d72'],
         ripple=['#83cdd2','#47a6bb','#287997','#b5e2d9'],foam='#d6f0df',
         shoal='#3bbac4',rock=['#4b626d','#7f9290','#b7b3a0','#dfd3b3'],
         grass=['#20565e','#447b70','#6b9c83','#a4bd91'],
         wall=['#8e9c91','#c7c5ad','#f1e0ba'],roof=['#20516e','#316b8b','#4898ac'],
         wood='#765c53',dark='#203e53',glass='#79dfde',lamp='#f8e3a9')
NIGHT=dict(sky=['#08182e','#102a48','#173c57','#26526a','#466980'],
         cloud=['#1d3d55','#2c5369','#54788b'],far='#28506a',mount='#1d435b',
         water=['#376780','#285973','#164761','#123c59','#0d314d','#0a263d'],
         ripple=['#4d8699','#2d667d','#23516c','#82bfc5'],foam='#8fc5c9',
         shoal='#226d83',rock=['#243e51','#3a5261','#5b7080','#87918d'],
         grass=['#173c4b','#27575d','#3a7270','#689487'],
         wall=['#475e69','#72848a','#a8a79b'],roof=['#142c46','#224a68','#316a81'],
         wood='#514a52',dark='#142b40',glass='#73f9ee',lamp='#ffd694')

def render(night=False):
    p=NIGHT if night else DAY
    rng=Random(37)
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    def rect(x1,y1,x2,y2,c): d.rectangle((x1,y1,x2,y2),fill=c)
    def poly(pts,c): d.polygon(pts,fill=c)
    def line(pts,c,w=1): d.line(pts,fill=c,width=w)
    def el(box,c): d.ellipse(box,fill=c)
    for y0,y1,c in zip([0,12,31,49,67],[11,30,48,66,78],p['sky']): rect(0,y0,W,y1,c)
    if night:
        for i in range(80):
            x,y=rng.randrange(W),rng.randrange(2,59)
            rect(x,y,x,y,rng.choice(['#b7dedb','#466980','#84b4bf']))
        el((300,10,332,42),'#aac6d3'); el((303,13,329,39),'#d1e5dd')
        el((317,10,339,34),p['sky'][1])
    else:
        el((290,10,333,53),'#bad7db'); el((295,14,328,47),'#ffedbc')
    # Clustered clouds: stepped silhouettes with layered edges.
    for cx,cy,s in [(18,13,1.0),(100,18,.65),(209,5,.72),(356,40,.72),(49,50,.55)]:
        pts=[(-18,14),(-14,9),(-5,9),(0,3),(12,0),(23,3),(29,8),(40,7),(46,13),(59,15),(65,20),(44,22),(4,21),(-18,20)]
        def scaled(points): return [(cx+round(x*s),cy+round(y*s)) for x,y in points]
        poly(scaled(pts),p['cloud'][0])
        poly(scaled([(-18,13),(-12,9),(-4,9),(0,3),(13,0),(23,4),(29,9),(39,8),(46,14),(59,15),(63,18),(34,18),(13,17),(-18,18)]),p['cloud'][1])
        poly(scaled([(-4,9),(1,4),(12,1),(19,3),(24,7),(18,8),(13,6),(7,9)]),p['cloud'][2])
    # Far Adriatic silhouettes.
    poly([(0,79),(0,67),(12,61),(23,65),(33,57),(45,62),(61,71),(76,73),(94,79)],p['far'])
    poly([(302,79),(324,69),(342,62),(351,64),(365,56),(377,64),(390,68),(399,72),(399,80)],p['far'])
    poly([(325,79),(345,68),(361,70),(372,65),(385,73),(399,74),(399,80)],p['mount'])
    for y0,y1,c in zip([79,87,99,117,137,159],[86,98,116,136,158,183],p['water']):rect(0,y0,W,y1,c)
    for i in range(340):
        y=rng.randrange(83,H); x=rng.randrange(W)
        l=rng.randrange(2, max(3, 6+(y-80)//4))
        line([(x,y),(min(W-1,x+l),y)],rng.choice(p['ripple'][:3]))
    for i in range(57):
        y=rng.randrange(83,164); x=int(316+rng.uniform(-1,1)*(8+(y-80)*.5))
        line([(x,y),(x+rng.randrange(2,8),y)],p['ripple'][3])
    # Irregular shoal and foam encircle the hidden island.
    poly([(56,128),(71,116),(102,110),(179,105),(227,103),(257,109),(281,123),(299,137),(279,151),(249,154),(231,163),(165,167),(109,155),(70,148),(56,136)],p['shoal'])
    coast=[(67,129),(75,115),(95,109),(123,111),(151,104),(187,101),(216,105),(236,112),(258,118),(275,131),(269,143),(245,145),(229,154),(182,158),(148,153),(118,150),(92,145),(72,141)]
    poly(coast,p['rock'][0])
    line(coast+[coast[0]],p['foam'],1)
    cliff=[(78,115),(89,100),(103,97),(112,89),(130,83),(146,80),(163,75),(183,75),(198,80),(220,84),(237,93),(249,109),(259,121),(263,135),(240,142),(228,148),(187,153),(163,149),(143,145),(118,144),(95,141),(81,132)]
    poly(cliff,p['rock'][1])
    poly([(78,115),(103,97),(114,88),(137,88),(129,105),(125,128),(115,141),(95,137),(81,132)],p['rock'][2])
    poly([(117,140),(128,123),(134,99),(142,89),(153,83),(168,87),(157,112),(163,128),(153,145)],p['rock'][3])
    poly([(172,81),(191,77),(213,85),(228,98),(231,111),(216,122),(208,144),(184,149),(172,143),(180,119)],p['rock'][2])
    poly([(231,100),(248,112),(259,122),(263,135),(243,141),(229,147),(234,131)],p['rock'][0])
    for x,y in [(90,122),(104,128),(116,114),(141,125),(146,134),(171,136),(205,134),(224,126),(244,132)]:
        line([(x,y),(x-3,y+4),(x-3,y+9)],p['rock'][0])
    # Grassy upper surface in rough clusters, an olive grove and a terracotta path.
    poly([(82,115),(89,99),(103,97),(112,89),(130,83),(146,80),(163,75),(183,75),(198,80),(220,84),(237,93),(249,109),(238,116),(214,110),(195,119),(168,111),(146,116),(128,110),(110,119)],p['grass'][1])
    poly([(90,105),(105,98),(118,90),(140,85),(163,79),(182,79),(194,86),(222,88),(236,99),(230,106),(207,103),(186,112),(165,104),(143,110),(123,103),(109,112)],p['grass'][2])
    poly([(118,99),(136,88),(161,82),(182,84),(201,89),(193,96),(169,98),(149,103),(140,102)],p['grass'][3])
    poly([(174,89),(183,93),(180,102),(165,111),(170,119),(182,122),(185,133),(180,135),(176,126),(165,122),(160,114),(168,104)],p['rock'][3])
    # Individual stepped pine/cypress sprites.
    def tree(x,y,h):
        rect(x-1,y-3,x+1,y+1,p['wood'])
        poly([(x,y-h),(x-3,y-h+5),(x-4,y-5),(x-2,y-1),(x+3,y-1),(x+4,y-6),(x+2,y-h+4)],p['grass'][0])
        line([(x-1,y-h+4),(x-2,y-6),(x-1,y-3)],p['grass'][2])
    for x,y,h in [(105,111,15),(113,102,21),(121,98,17),(132,98,13),(218,100,18),(225,103,24),(232,109,17),(94,113,11),(240,109,12)]:
        tree(x,y,h)
    # Small white stucco programmer's workshop, blue tiled roof and visible glowing desk.
    poly([(141,75),(157,69),(200,69),(210,76),(210,98),(141,98)],p['wall'][0])
    rect(145,73,192,96,p['wall'][2])
    poly([(192,73),(210,78),(210,97),(192,96)],p['wall'][1])
    poly([(137,74),(157,57),(184,57),(201,74)],p['dark'])
    poly([(140,72),(158,59),(184,59),(198,72)],p['roof'][1])
    poly([(184,59),(201,65),(214,77),(198,72)],p['roof'][0])
    for yy,start in [(63,154),(66,150),(69,146)]:
        line([(start,yy),(192,yy)],p['roof'][2])
    rect(177,53,182,60,p['wall'][0]);rect(176,52,183,54,p['roof'][0])
    rect(151,78,162,87,p['dark']);rect(153,80,160,85,p['glass'])
    line([(156,80),(156,85)],p['roof'][0]);line([(153,83),(160,83)],p['roof'][0])
    rect(170,77,185,90,p['dark'])
    rect(172,79,183,88,p['lamp'] if night else p['roof'][1])
    rect(174,82,181,86,p['glass']);line([(175,83),(180,83)],p['dark'])
    rect(173,88,182,89,p['wood'])
    rect(196,82,203,96,p['dark']);rect(198,84,201,94,p['roof'][1])
    rect(202,90,202,90,p['lamp']);line([(141,98),(210,98)],p['dark'])
    # Stone terrace, outside desk and little water laptop, long pier.
    poly([(199,103),(222,98),(238,107),(219,116),(203,113)],p['rock'][2])
    line([(201,104),(220,101),(232,107)],p['rock'][3])
    rect(215,100,224,101,p['wood']);rect(216,102,217,106,p['dark']);rect(223,102,223,106,p['dark'])
    poly([(218,99),(219,93),(225,93),(224,99)],p['glass'])
    line([(219,99),(226,99)],p['foam'])
    poly([(179,135),(188,133),(212,158),(204,162)],p['wood'])
    line([(180,135),(205,160)],p['wall'][1])
    for j in range(6):
        x=181+j*4;y=136+j*4
        line([(x,y),(x+7,y-3)],p['rock'][2])
    for x,y in [(190,144),(202,157),(212,157)]:
        rect(x,y,x+1,y+7,p['dark'])
    # Little blue skiff tied to the dock.
    poly([(217,156),(228,155),(242,159),(239,164),(224,165),(218,162)],p['dark'])
    poly([(218,155),(229,154),(241,158),(236,162),(224,162)],p['roof'][2])
    line([(223,157),(237,159)],p['wall'][2]);line([(218,156),(213,157)],p['wood'])
    # A few seabirds / distant stars and shore wave breaks.
    for x,y in [(66,39),(79,44),(261,54),(275,50)]:
        line([(x-3,y-2),(x,y),(x+3,y-2)],p['cloud'][2])
    for x,y,l in [(57,135,12),(69,150,21),(105,157,12),(251,153,11),(272,142,13),(285,125,8),(158,165,25)]:
        line([(x,y),(x+l,y)],p['foam'])
    # Keep every pixel crisp at desktop, and allow mobile downscaling.
    im.resize((W*3,H*3),Image.Resampling.NEAREST).save(OUT/f"isola-pixel-{'night' if night else 'day'}.png",optimize=True)

if __name__=='__main__':
    render(False); render(True)
