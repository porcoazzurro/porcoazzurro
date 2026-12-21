"""Render the original Azzurro terminal card. Requires Pillow + DejaVu Sans Mono.
Only explicitly supplied public GitHub statistics are displayed.
"""
from pathlib import Path
import argparse
import math
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
W, H = 900, 390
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
    chars = " .:-=+*#%@"
    cols, rows = 38, 28
    pixels = portrait().resize((cols, rows), Image.Resampling.LANCZOS)
    f=font(13)
    for row in range(rows):
        for col in range(cols):
            r,g,b=pixels.getpixel((col,row))
            lum=(.2126*r+.7152*g+.0722*b)/255
            k=round(max(0,min(1,(lum-.09)/.78))*9)
            if k<=0:
                continue
            color=("#3e6b7c" if k==1 else "#508b9d" if k==2 else
                   "#57adc4" if k<=4 else "#79cada" if k<=6 else
                   "#a7eced" if k<=8 else "#edf7ed")
            d.text((x+col*8.0,y+row*10.1),chars[k],font=f,fill=color)

def render(args):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    d.rounded_rectangle((2,2,W-3,H-3),radius=12,fill=BG,outline=EDGE,width=2)
    d.rounded_rectangle((3,3,W-4,48),radius=10,fill="#102f42")
    d.rectangle((3,34,W-4,48),fill="#102f42")
    d.line((18,48,W-20,48),fill=EDGE,width=1)
    for i,c in enumerate(["#5c8598","#528fa3","#72d9e6"]):
        x=22+20*i;d.ellipse((x,19,x+10,29),fill=c)
    d.text((87,12),"porco@isola:~$ whoami",font=font(23,True),fill=CYAN)
    d.line((344,66,344,365),fill="#305568")
    draw_ascii(d,20,65)
    d.text((20,348),"ASCII / AZZURRO",font=font(17),fill=MUTED)
    x=367
    d.text((x,67),"@porcoazzurro",font=font(35,True),fill=INK)
    for y,k,v in [(124,"Role","Programmer"),(164,"Home","Isola Azzurra"),(204,"Focus","Algorithms · AI")]:
        d.text((x,y),k,font=font(24,True),fill=CYAN)
        d.text((x+103,y),v,font=font(24),fill=INK)
    d.line((x,247,W-25,247),fill="#305568")
    d.text((x,258),f"{args.public_repos} public repositories",font=font(25,True),fill=INK)
    d.text((x,293),f"{args.public_repos-args.public_forks} original · {args.public_forks} forked",font=font(22),fill=CYAN)
    d.text((x,330),args.snapshot,font=font(18),fill=MUTED)
    im.save(OUT/"profile-terminal-v2.png",optimize=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--public-repos",type=int,required=True)
    p.add_argument("--public-forks",type=int,required=True)
    p.add_argument("--snapshot",required=True,help="Date on which public statistics were checked")
    args=p.parse_args()
    if not 0 <= args.public_forks <= args.public_repos:
        p.error("public-forks must be between 0 and public-repos")
    render(args)
