"""Render the original Azzurro terminal card. Requires Pillow + DejaVu Sans Mono.
Only explicitly supplied public GitHub statistics are displayed.
"""
from pathlib import Path
import argparse
import math
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
W, H = 1180, 438
BG = "#071a29"
INK = "#d6edf3"
MUTED = "#83adbc"
CYAN = "#71dded"
EDGE = "#2d6175"

def font(size, bold=False):
    return ImageFont.truetype("DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf", size)

def portrait():
    # Original stylized pig programmer. No real person or source photograph.
    im = Image.new("RGB", (460, 390), "#071a29")
    d = ImageDraw.Draw(im)
    # Shirt, collar, and broad silhouette.
    d.polygon([(59,389),(69,353),(104,330),(168,309),(201,300),(258,300),(299,309),(357,333),
               (400,359),(407,389)],fill="#276878")
    d.polygon([(76,389),(86,356),(147,329),(192,333),(225,389)],fill="#3d8faa")
    d.polygon([(392,389),(374,353),(309,329),(267,333),(235,389)],fill="#216375")
    d.polygon([(154,322),(188,308),(228,343),(199,378)],fill="#72bbcb")
    d.polygon([(278,309),(309,324),(261,379),(228,343)],fill="#418aa5")
    # Ears: asymmetric, gently folded.
    d.polygon([(133,115),(100,77),(62,86),(38,114),(41,164),(62,204),(94,186),(130,156)],
              fill="#4f9cb1")
    d.polygon([(112,124),(84,99),(63,112),(65,155),(82,175),(111,148)],fill="#22566e")
    d.polygon([(325,113),(356,76),(398,84),(425,119),(418,164),(397,204),(362,185),(329,151)],
              fill="#4f9cb1")
    d.polygon([(344,125),(371,100),(397,112),(390,155),(377,176),(347,149)],fill="#22566e")
    # Neck behind head.
    d.ellipse((162,277,297,343),fill="#387f91")
    # Pig face, rounded cheeks and snout.
    d.ellipse((103,78,356,323),fill="#5ab1bf")
    d.ellipse((111,85,344,290),fill="#73c6d1")
    d.polygon([(136,204),(159,249),(181,279),(224,296),(268,286),(305,257),(329,211),
               (322,269),(290,299),(258,315),(198,315),(163,298),(139,268)],fill="#3c859b")
    d.ellipse((124,206,183,252),fill="#5baab9")
    d.ellipse((277,205,333,252),fill="#5baab9")
    # Hair: ragged dark silhouette with sparse highlighted tufts.
    d.polygon([(107,137),(107,101),(126,75),(141,50),(177,48),(201,34),(236,44),
               (259,36),(292,55),(319,68),(343,100),(352,139),(319,124),(308,92),
               (280,110),(269,79),(251,111),(217,86),(204,114),(181,88),(161,126),
               (146,111),(132,143)],fill="#173849")
    for pts in [[(132,89),(158,58),(194,53)],[(180,77),(208,47),(243,58)],
                [(248,60),(276,51),(300,73)],[(284,83),(310,75),(329,101)]]:
        d.line(pts,fill="#448494",width=6)
    # Sunglasses with bridge, glints and subtly thick temples.
    d.line([(101,151),(129,155)],fill="#163243",width=13)
    d.line([(331,154),(356,145)],fill="#163243",width=13)
    d.rounded_rectangle((115,140,217,199),radius=24,fill="#102b3e",outline="#9bd3d7",width=4)
    d.rounded_rectangle((243,140,345,199),radius=24,fill="#102b3e",outline="#9bd3d7",width=4)
    d.line([(214,158),(246,158)],fill="#173849",width=12)
    d.line([(133,152),(171,152)],fill="#72aebf",width=5)
    d.line([(261,152),(299,152)],fill="#72aebf",width=5)
    # Snout in bright cyan, with distinct nostrils.
    d.ellipse((175,199,284,261),fill="#a2dcd8",outline="#dcf4e9",width=4)
    d.ellipse((195,215,216,239),fill="#215369")
    d.ellipse((243,215,264,239),fill="#215369")
    d.arc((188,243,272,280),10,170,fill="#1e566a",width=5)
    d.line([(202,281),(254,281)],fill="#2d6e80",width=3)
    return im

def draw_ascii(d, x, y):
    # The portrait is drawn as actual character cells, not embedded raster art.
    chars = " .:-=+*#%@"
    cols, rows = 49, 30
    pixels = portrait().resize((cols, rows), Image.Resampling.LANCZOS)
    f=font(14)
    for row in range(rows):
        for col in range(cols):
            r,g,b=pixels.getpixel((col,row))
            # luminance-derived density plus a color-aware cyan palette.
            lum=(.2126*r+.7152*g+.0722*b)/255
            k=round(max(0,min(1,(lum-.09)/.78))*9)
            if k<=0:
                if (row*13+col*17)%19==0:
                    d.text((x+col*8.3,y+row*10.7),".",font=f,fill="#254353")
                continue
            glyph=chars[k]
            if k==1: color="#3e6b7c"
            elif k==2: color="#508b9d"
            elif k in (3,4): color="#57adc4"
            elif k in (5,6): color="#79cada"
            elif k in (7,8): color="#a7eced"
            else: color="#edf7ed"
            d.text((x+col*8.3,y+row*10.7),glyph,font=f,fill=color)

def render(args):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    # Azure terminal frame with deliberately asymmetric panel grid.
    d.rounded_rectangle((2,2,W-3,H-3),radius=14,fill=BG,outline=EDGE,width=2)
    d.rounded_rectangle((3,3,W-4,48),radius=12,fill="#102f42")
    d.rectangle((3,34,W-4,48),fill="#102f42")
    d.line((18,48,W-20,48),fill=EDGE,width=1)
    for i,c in enumerate(["#5c8598","#528fa3","#72d9e6"]):
        x=25+20*i;d.ellipse((x,19,x+10,29),fill=c)
    d.text((93,15),"porco@isola:~$ profile --public",font=font(19,True),fill=CYAN)
    text="ISOLA AZZURRA"
    d.text((W-26-d.textlength(text,font=font(17)),17),text,font=font(17),fill=MUTED)
    d.line((462,68,462,415),fill="#305568",width=1)
    draw_ascii(d,26,68)
    d.text((26,391),"AZZURRO / ASCII PORTRAIT",font=font(15),fill=MUTED)
    x=488
    d.text((x,69),"PORCO AZZURRO",font=font(34,True),fill=INK)
    d.text((x,113),"Un porco in cerca di libertà.",font=font(19),fill=CYAN)
    fields=[
        ("Handle","@porcoazzurro"),
        ("Role","Programmer"),
        ("Home","Isola Azzurra (fictional)"),
        ("Explores","Algorithms · AI · systems"),
    ]
    for i,(k,v) in enumerate(fields):
        y=156+i*32
        d.text((x,y),k,font=font(20,True),fill=CYAN)
        d.text((x+146,y),v,font=font(20),fill=INK)
    d.line((x,290,W-26,290),fill="#305568",width=1)
    d.text((x,303),"PUBLIC GITHUB SNAPSHOT",font=font(15,True),fill=MUTED)
    d.text((x,332),f"Repositories: {args.public_repos}",font=font(20),fill=INK)
    d.text((x+290,332),f"Original: {args.public_repos-args.public_forks}  /  Forked: {args.public_forks}",font=font(20),fill=INK)
    d.text((x,362),args.snapshot,font=font(15),fill=MUTED)
    d.text((x,394),"$ echo 'Lost in code. Found at sea.'",font=font(19,True),fill=CYAN)
    im.save(OUT/"profile-terminal.png",optimize=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--public-repos",type=int,required=True)
    p.add_argument("--public-forks",type=int,required=True)
    p.add_argument("--snapshot",required=True,help="Date on which public statistics were checked")
    args=p.parse_args()
    if not 0 <= args.public_forks <= args.public_repos:
        p.error("public-forks must be between 0 and public-repos")
    render(args)
