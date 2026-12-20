"""Render the fictional island console. Requires Pillow and DejaVu Sans Mono."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H = 1000, 170
BG, BORDER, HEADER = "#071d2c", "#254b60", "#102e41"
TEAL, PALE, MUTED = "#72d9e9", "#e5eff4", "#89afc3"
font = ImageFont.truetype("DejaVuSansMono.ttf", 26)
small = ImageFont.truetype("DejaVuSansMono.ttf", 17)

def render(command: str, response: str, cursor: bool = False):
    image = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((1, 1, W - 2, H - 2), radius=12, fill=BG, outline=BORDER, width=2)
    draw.rounded_rectangle((2, 2, W - 3, 43), radius=10, fill=HEADER)
    draw.rectangle((2, 31, W - 3, 43), fill=HEADER)
    for i, color in enumerate(("#558397", "#6c9fb1", TEAL)):
        x = 23 + 18 * i
        draw.ellipse((x, 17, x+9, 26), fill=color)
    draw.text((88, 12), "isola azzurra / local console", font=small, fill=MUTED)
    draw.line((27, 47, W - 28, 47), fill=BORDER, width=1)
    prompt = "porco@isola:~$ "
    draw.text((30, 60), prompt, font=font, fill=TEAL)
    start = 30 + draw.textlength(prompt, font=font)
    draw.text((start, 60), command, font=font, fill=PALE)
    if cursor:
        end = start + draw.textlength(command, font=font)
        draw.rectangle((int(end)+2, 64, int(end)+13, 89), fill=TEAL)
    draw.text((30, 105), response, font=font, fill=PALE)
    return image

frames = [render("whoami"[:i], "", True) for i in range(7)]
times = [350, 110, 110, 110, 110, 110, 500]
frames += [render("whoami", "A work in progress.")]
times += [4500]

# Leave the completed message on screen instead of looping indefinitely.
frames[0].save(ROOT / "island-console.gif", save_all=True, append_images=frames[1:],
               duration=times, optimize=True, disposal=1)
