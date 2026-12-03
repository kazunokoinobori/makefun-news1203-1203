#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image: one editorial scene.

Scene: the El Nino-charged storm that swamped Southern California.
A flooded Los Angeles street at nightfall in the rain: a car drowned
to its roof with its headlights still burning under the water, a
rescue helicopter's searchlight cutting through the downpour onto a
small orange rescue boat. Contrast: cold storm dark against the warm
glow of the headlights and the searchlight beam.

Facts shown (all verified against at least two news sources, 3 Dec 2026):
- A powerful El Nino-charged storm swamped Southern California on
  1-2 Dec; Ventura County saw nearly 10 inches of rain in 24 hours.
- Cars were submerged to their rooftops in Thousand Oaks; dozens of
  people were rescued from raging floodwater by helicopter and boat.
- The National Weather Service issued a rare Level 4 of 4 flash
  flood risk. One 72-year-old man was missing, presumed dead, after
  a debris flow struck his home in Lake Sherwood.
Text in the image is minimal and real: the date, one headline, one
subline. No numbers appear in the picture that the picture does not
show. Output: 1024x1024 PNG, under 1 MiB.
"""

import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
OUT = "entry.png"

random.seed(20261203)

# ---------------------------------------------------------------- palette
SKY_TOP = (16, 24, 34)
SKY_MID = (38, 52, 66)
SKY_LOW = (74, 88, 100)
HILL_DARK = (43, 38, 30)
HILL_MUD = (96, 74, 48)
WATER_DEEP = (52, 44, 28)
WATER_MID = (104, 82, 48)
WATER_LIGHT = (150, 122, 74)
FOAM = (216, 207, 184)
ORANGE = (232, 106, 28)
BEAM = (255, 232, 170)
HEADLIGHT = (255, 217, 122)
WHITE = (244, 242, 235)
BLACK = (10, 12, 15)

img = Image.new("RGB", (W, H), SKY_TOP)
d = ImageDraw.Draw(img, "RGBA")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(top, y0, y1, c0, c1):
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        d.line([(0, y), (W, y)], fill=lerp(c0, c1, t))


def font(size, bold=True):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


# ------------------------------------------------------------------- sky
vgrad(None, 0, 470, SKY_TOP, SKY_LOW)

# Heavy cloud masses: overlapping dark ellipses, softened.
clouds = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(clouds)
for (cx, cy, rx, ry, shade) in [
    (150, 90, 260, 70, (22, 30, 40, 200)),
    (480, 60, 300, 80, (18, 25, 34, 210)),
    (820, 110, 280, 75, (24, 33, 44, 200)),
    (300, 190, 320, 70, (30, 40, 52, 180)),
    (700, 210, 300, 65, (26, 36, 48, 180)),
    (60, 260, 240, 60, (34, 45, 58, 160)),
    (950, 280, 220, 60, (30, 42, 54, 160)),
]:
    cd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=shade)
clouds = clouds.filter(ImageFilter.GaussianBlur(18))
img.paste(Image.alpha_composite(img.convert("RGBA"), clouds).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# Lightning fork, far right, with a pale glow behind it.
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([830, 60, 1010, 330], fill=(245, 233, 200, 60))
glow = glow.filter(ImageFilter.GaussianBlur(40))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
bolt = [(905, 95), (880, 180), (905, 175), (872, 290), (898, 285), (860, 400)]
d.line(bolt, fill=(255, 244, 200, 235), width=7, joint="curve")
d.line(bolt, fill=(255, 255, 255, 255), width=2, joint="curve")

# ------------------------------------------------------- hills + mudflow
# Fire-scarred ridge: dark silhouette with a brown debris-flow scar
# pouring down its face toward the street.
d.polygon([(0, 470), (240, 380), (520, 430), (760, 370), (1024, 430),
           (1024, 560), (0, 560)], fill=HILL_DARK)
d.polygon([(300, 420), (470, 395), (640, 480), (760, 560), (430, 560),
           (330, 480)], fill=HILL_MUD)
for i in range(14):
    x = 360 + i * 26 + random.randint(-8, 8)
    y0 = 410 + abs(x - 540) // 5
    d.line([(x, y0), (x + random.randint(-14, 4), y0 + random.randint(50, 110))],
           fill=(120, 94, 58, 130), width=7)
# Scorched trees on the ridge: thin black trunks, no leaves.
for (x, y, h) in [(120, 430, 55), (180, 420, 70), (640, 400, 60),
                  (900, 410, 65), (980, 425, 50)]:
    d.line([(x, y), (x + 6, y - h)], fill=(12, 11, 10, 255), width=4)
    d.line([(x + 3, y - h + 18), (x + 22, y - h - 6)], fill=(12, 11, 10, 255), width=3)
    d.line([(x + 3, y - h + 26), (x - 18, y - h + 2)], fill=(12, 11, 10, 255), width=3)

# ------------------------------------------------------------ flood water
# The street is gone under churning brown water, diagonal perspective.
vgrad(None, 520, H, WATER_DEEP, WATER_MID)
# Current streaks: long pale slashes flowing bottom-left to top-right.
for _ in range(90):
    x = random.randint(-40, W)
    y = random.randint(540, H - 20)
    ln = random.randint(40, 150)
    d.line([(x, y), (x + ln, y - ln // 4)],
           fill=(FOAM[0], FOAM[1], FOAM[2], random.randint(28, 70)), width=3)
# Foam patches and swirling eddies around the car and the boat.
for (cx, cy, r) in [(300, 700, 90), (300, 700, 130), (740, 800, 80),
                    (740, 800, 120), (120, 900, 70), (900, 920, 80)]:
    for k in range(14):
        a = random.uniform(0, 2 * math.pi)
        rr = random.uniform(r * 0.4, r)
        px, py = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.45
        d.ellipse([px - 7, py - 3, px + 7, py + 3],
                  fill=(FOAM[0], FOAM[1], FOAM[2], random.randint(50, 110)))
# A submerged road marking, barely visible through the water.
d.line([(60, 980), (420, 880)], fill=(220, 200, 140, 70), width=10)

# ------------------------------------------------------- the drowned car
# Roof, windshield and one mirror poke out of the water, tilted;
# its headlights still burn beneath the surface.
car_x, car_y = 300, 690
d.polygon([(car_x - 150, car_y + 10), (car_x - 110, car_y - 52),
           (car_x + 40, car_y - 58), (car_x + 130, car_y - 6),
           (car_x + 150, car_y + 14), (car_x - 150, car_y + 14)],
          fill=(24, 30, 38))
d.polygon([(car_x - 96, car_y - 46), (car_x + 28, car_y - 50),
           (car_x + 52, car_y - 12), (car_x - 92, car_y - 10)],
          fill=(88, 112, 132))
d.line([(car_x - 96, car_y - 46), (car_x + 28, car_y - 50),
        (car_x + 52, car_y - 12), (car_x - 92, car_y - 10),
        (car_x - 96, car_y - 46)], fill=(200, 220, 235, 220), width=3)
# Roof rack and mirror.
d.line([(car_x - 60, car_y - 56), (car_x + 10, car_y - 58)],
       fill=(10, 12, 14), width=5)
d.ellipse([car_x + 128, car_y - 26, car_x + 148, car_y - 10], fill=(24, 30, 38))
# Headlight glow bleeding up through the murky water.
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
for (hx, hy) in [(car_x - 120, car_y + 42), (car_x + 110, car_y + 42)]:
    hd.ellipse([hx - 70, hy - 46, hx + 70, hy + 46], fill=(255, 217, 122, 90))
    hd.ellipse([hx - 34, hy - 22, hx + 34, hy + 22], fill=(255, 230, 150, 150))
halo = halo.filter(ImageFilter.GaussianBlur(16))
img.paste(Image.alpha_composite(img.convert("RGBA"), halo).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
for (hx, hy) in [(car_x - 120, car_y + 42), (car_x + 110, car_y + 42)]:
    d.ellipse([hx - 14, hy - 8, hx + 14, hy + 8], fill=HEADLIGHT)
    d.ellipse([hx - 6, hy - 4, hx + 6, hy + 4], fill=(255, 255, 240))

# ------------------------------------------------- leaning palm + debris
# A palm bent by wind and water, fronds dragging in the flood.
px, py = 905, 560
d.line([(px, py + 260), (px - 60, py + 40)], fill=(52, 40, 26), width=16)
for ang in range(-70, 71, 28):
    a = math.radians(ang - 90)
    ex = px - 60 + 95 * math.cos(a)
    ey = py + 40 + 95 * math.sin(a) * 0.6
    d.line([(px - 60, py + 40), (ex, ey)], fill=(38, 62, 34), width=9)
    d.line([(ex, ey), (ex + 22, ey + 26)], fill=(30, 50, 28), width=5)
# Floating debris: a branch, a bin, a plank.
d.line([(120, 830), (210, 800)], fill=(60, 46, 28), width=10)
d.line([(150, 815), (170, 790)], fill=(60, 46, 28), width=6)
d.rounded_rectangle([560, 850, 620, 900], radius=8, fill=(40, 70, 60))
d.line([(560, 850), (620, 850)], fill=(30, 52, 44), width=6)
d.polygon([(820, 880), (900, 860), (920, 878), (840, 898)], fill=(90, 66, 38))

# ------------------------------------------- helicopter + searchlight
# Silhouette top-right; its beam is the picture's spine, landing on
# the rescue boat below.
hx, hy = 660, 205
beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(beam)
bd.polygon([(hx - 18, hy + 14), (hx + 18, hy + 14), (830, 830), (660, 830)],
           fill=(255, 232, 170, 46))
beam = beam.filter(ImageFilter.GaussianBlur(6))
img.paste(Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# Rotor, body, tail, skids.
d.line([(hx - 105, hy - 26), (hx + 105, hy - 26)], fill=BLACK, width=7)
d.line([(hx - 105, hy - 26), (hx + 105, hy - 26)], fill=(60, 70, 80, 160), width=2)
d.ellipse([hx - 62, hy - 22, hx + 62, hy + 26], fill=BLACK)
d.polygon([(hx + 55, hy - 8), (hx + 140, hy - 16), (hx + 140, hy + 2),
           (hx + 55, hy + 10)], fill=BLACK)
d.polygon([(hx + 126, hy - 16), (hx + 142, hy - 48), (hx + 152, hy - 46),
           (hx + 146, hy - 12)], fill=BLACK)
d.line([(hx - 40, hy + 26), (hx - 46, hy + 44)], fill=BLACK, width=5)
d.line([(hx + 40, hy + 26), (hx + 46, hy + 44)], fill=BLACK, width=5)
d.line([(hx - 46, hy + 44), (hx + 46, hy + 44)], fill=BLACK, width=5)
# Searchlight housing glow.
d.ellipse([hx - 14, hy + 8, hx + 14, hy + 36], fill=(255, 240, 190))
d.ellipse([hx - 7, hy + 14, hx + 7, hy + 30], fill=(255, 255, 240))

# ------------------------------------------------------- rescue boat
# Small orange inflatable with one rescuer in the beam's pool of light.
bx, by = 745, 800
d.ellipse([bx - 95, by - 18, bx + 95, by + 26], fill=(200, 60, 20))
d.ellipse([bx - 70, by - 10, bx + 70, by + 16], fill=(120, 30, 14))
d.polygon([(bx - 70, by - 8), (bx + 70, by - 8), (bx + 58, by + 14),
           (bx - 58, by + 14)], fill=(150, 44, 18))
# Rescuer: orange jacket, helmet, reaching toward the car.
d.ellipse([bx - 12, by - 52, bx + 14, by - 26], fill=(240, 240, 230))  # helmet
d.polygon([(bx - 16, by - 28), (bx + 18, by - 28), (bx + 24, by + 2),
           (bx - 22, by + 2)], fill=ORANGE)
d.line([(bx + 16, by - 20), (bx + 52, by - 44)], fill=ORANGE, width=9)
d.line([(bx + 52, by - 44), (bx + 66, by - 30)], fill=(240, 240, 230), width=6)
# Life ring floating between boat and car.
d.ellipse([bx - 190, by + 6, bx - 150, by + 46], outline=ORANGE, width=10)
d.ellipse([bx - 178, by + 18, bx - 162, by + 34], outline=(240, 240, 230), width=4)

# ------------------------------------------------------------------ rain
for _ in range(420):
    x = random.randint(0, W)
    y = random.randint(0, H)
    ln = random.randint(14, 34)
    d.line([(x, y), (x - 7, y + ln)], fill=(210, 225, 235, random.randint(40, 95)),
           width=2)
# Rain splashes on the water.
for _ in range(60):
    x = random.randint(20, W - 20)
    y = random.randint(560, H - 30)
    d.arc([x - 9, y - 4, x + 9, y + 4], 180, 360, fill=(230, 235, 240, 120), width=2)

# ------------------------------------------------------------------ text
# One short headline, the date, one subline. All of it true and
# consistent with the picture: no numbers the picture does not show.
d.rectangle([0, 0, W, 168], fill=(8, 11, 15, 150))
d.text((48, 30), "3 DECEMBER 2026", font=font(30), fill=(255, 214, 130))
d.text((48, 66), "CALIFORNIA UNDER WATER", font=font(56), fill=WHITE)
d.rectangle([48, 152, 240, 158], fill=ORANGE)

d.rectangle([0, H - 62, W, H], fill=(8, 11, 15))
d.text((48, H - 48),
       "El Niño storm swamps Southern California — rescues under way",
       font=font(26), fill=WHITE)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT)
