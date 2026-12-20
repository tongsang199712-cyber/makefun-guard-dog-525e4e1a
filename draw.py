"""World's Worst Guard Dog: The Snack Heist.

Draws one wordless cartoon frame with PIL: a beaming guard dog in a
security cap boosts a smug raccoon onto the kitchen counter so the
raccoon can raid the cookie jar. Writes /output/entry.png (1024x1024).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw

S = 2  # supersample factor; final image is downscaled to 1024x1024
W = 1024 * S
H = 1024 * S

# palette
WALL = (250, 238, 214)
WALL_SHADE = (243, 224, 188)
FLOOR = (222, 184, 135)
FLOOR_LINE = (205, 166, 116)
COUNTER_TOP = (176, 120, 74)
COUNTER_FRONT = (150, 98, 58)
COUNTER_DARK = (128, 80, 45)
OUTLINE = (74, 48, 32)
DOG = (240, 178, 92)
DOG_DARK = (214, 145, 62)
DOG_CREAM = (252, 231, 195)
DOG_EAR = (186, 116, 52)
CAP = (52, 84, 140)
CAP_DARK = (38, 62, 106)
BADGE = (250, 204, 72)
RACCOON = (128, 130, 140)
RACCOON_DARK = (84, 86, 98)
RACCOON_LIGHT = (196, 198, 206)
MASK = (52, 52, 62)
COOKIE = (196, 132, 70)
COOKIE_DARK = (120, 72, 34)
CHIP = (92, 54, 28)
JAR = (210, 232, 238)
JAR_EDGE = (140, 180, 196)
PINK = (244, 140, 150)
WHITE = (255, 255, 255)
BLACK = (40, 32, 28)
RED = (214, 74, 64)
GREEN = (110, 176, 96)


def sc(v):
    return v * S


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
              fill=fill, outline=outline, width=sc(width))


def rect(d, box, fill, outline=None, width=1):
    d.rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                fill=fill, outline=outline, width=sc(width))


def rrect(d, box, radius, fill, outline=None, width=1):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])],
                        radius=sc(radius), fill=fill, outline=outline,
                        width=sc(width))


def line(d, pts, fill, width=3):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width),
           joint="curve")


def poly(d, pts, fill, outline=None, width=1):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill, outline=outline,
              width=sc(width))


def arc(d, box, start, end, fill, width=3):
    d.arc([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], start, end,
          fill=fill, width=sc(width))


def pie(d, box, start, end, fill, outline=None, width=1):
    d.pieslice([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], start, end,
               fill=fill, outline=outline, width=sc(width))


def cookie(d, cx, cy, r, tilt=0):
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), COOKIE, COOKIE_DARK, 3)
    for dx, dy in [(-0.4, -0.3), (0.3, -0.45), (0.05, 0.1), (-0.3, 0.4),
                   (0.45, 0.3)]:
        ellipse(d, (cx + dx * r - r * 0.14, cy + dy * r - r * 0.14,
                    cx + dx * r + r * 0.14, cy + dy * r + r * 0.14), CHIP)


def draw_scene():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    # ---- kitchen backdrop (kept simple) ----
    rect(d, (0, 0, 1024, 760), WALL)
    rect(d, (0, 760, 1024, 1024), FLOOR)
    for x in range(60, 1024, 150):
        line(d, [(x, 770), (x - 40, 1024)], FLOOR_LINE, 3)
    # window with moonlight, top-left
    rrect(d, (52, 52, 268, 268), 14, (120, 160, 205), OUTLINE, 4)
    line(d, [(160, 52), (160, 268)], OUTLINE, 4)
    line(d, [(52, 160), (268, 160)], OUTLINE, 4)
    ellipse(d, (86, 82, 142, 138), (250, 240, 190))
    ellipse(d, (196, 196, 214, 214), WHITE)
    ellipse(d, (104, 206, 118, 220), WHITE)
    # hanging pans silhouette hints (simple circles, no text)
    ellipse(d, (330, 70, 402, 142), (170, 172, 180), OUTLINE, 3)
    line(d, [(366, 70), (366, 44)], OUTLINE, 5)
    ellipse(d, (428, 84, 486, 142), (190, 192, 200), OUTLINE, 3)
    line(d, [(457, 84), (457, 44)], OUTLINE, 5)

    # ---- counter (right half) ----
    rect(d, (470, 560, 1024, 600), COUNTER_TOP, OUTLINE, 4)
    rect(d, (486, 600, 1024, 880), COUNTER_FRONT, OUTLINE, 4)
    rect(d, (520, 640, 700, 800), COUNTER_DARK, OUTLINE, 3)
    rect(d, (730, 640, 920, 800), COUNTER_DARK, OUTLINE, 3)
    ellipse(d, (600, 712, 624, 736), BADGE, OUTLINE, 3)
    ellipse(d, (815, 712, 839, 736), BADGE, OUTLINE, 3)

    # snacks on the counter: cookie jar + fruit bowl + cake stand
    # cookie jar (glass) with cookies inside
    rrect(d, (700, 420, 820, 560), 18, JAR, JAR_EDGE, 4)
    cookie(d, 735, 520, 26)
    cookie(d, 782, 528, 24)
    cookie(d, 758, 486, 25)
    # lid shoved aside, hanging off the jar's left rim
    rrect(d, (648, 392, 766, 422), 10, RED, OUTLINE, 4)
    ellipse(d, (694, 378, 718, 398), RED, OUTLINE, 3)
    # cake stand with a slice missing
    ellipse(d, (856, 548, 1010, 572), (230, 230, 235), OUTLINE, 3)
    rect(d, (922, 500, 944, 552), (200, 200, 208), OUTLINE, 3)
    pie(d, (862, 440, 1004, 548), 180, 360, (250, 196, 210), OUTLINE, 4)
    ellipse(d, (924, 428, 950, 454), RED, OUTLINE, 3)
    line(d, [(937, 428), (946, 412)], GREEN, 4)
    # apple bowl sitting on the counter
    pie(d, (492, 512, 606, 586), 0, 180, (120, 160, 200), OUTLINE, 4)
    ellipse(d, (512, 492, 552, 532), RED, OUTLINE, 3)
    ellipse(d, (542, 486, 584, 528), GREEN, OUTLINE, 3)
    line(d, [(532, 494), (538, 476)], COOKIE_DARK, 4)

    # ---- the guard dog (left, standing tall, boosting the raccoon) ----
    # wagging tail sweeping out to the left with motion arcs
    arc(d, (28, 540, 260, 800), 290, 80, DOG_DARK, 30)
    arc(d, (16, 516, 292, 830), 298, 72, (240, 200, 150), 7)
    arc(d, (8, 492, 322, 862), 306, 64, (240, 200, 150), 7)
    # hind legs + feet
    rrect(d, (210, 700, 290, 920), 30, DOG, OUTLINE, 4)
    rrect(d, (330, 700, 410, 920), 30, DOG, OUTLINE, 4)
    ellipse(d, (190, 896, 310, 946), DOG_DARK, OUTLINE, 4)
    ellipse(d, (318, 896, 438, 946), DOG_DARK, OUTLINE, 4)
    # body
    ellipse(d, (180, 470, 470, 780), DOG, OUTLINE, 5)
    ellipse(d, (250, 560, 410, 740), DOG_CREAM)
    # security vest stripe + star badge (no lettering)
    arc(d, (196, 520, 454, 700), 20, 160, CAP, 20)
    cx, cy, r = 325, 618, 26
    star = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        star.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(d, star, BADGE, OUTLINE, 3)
    # raised front legs: paws gripping the stool legs, boosting the thief
    line(d, [(420, 560), (505, 462)], DOG, 44)
    ellipse(d, (478, 430, 540, 484), DOG_CREAM, OUTLINE, 4)
    line(d, [(430, 610), (612, 472)], DOG, 44)
    ellipse(d, (586, 440, 648, 494), DOG_CREAM, OUTLINE, 4)
    # boost stool held aloft
    rrect(d, (470, 392, 640, 424), 10, (160, 110, 66), OUTLINE, 4)
    rect(d, (488, 424, 512, 470), (140, 94, 54), OUTLINE, 3)
    rect(d, (598, 424, 622, 470), (140, 94, 54), OUTLINE, 3)
    # head
    ellipse(d, (150, 250, 470, 540), DOG, OUTLINE, 5)
    # floppy ears
    ellipse(d, (128, 300, 220, 480), DOG_EAR, OUTLINE, 4)
    ellipse(d, (400, 300, 492, 480), DOG_EAR, OUTLINE, 4)
    # muzzle
    ellipse(d, (230, 400, 400, 520), DOG_CREAM, OUTLINE, 4)
    ellipse(d, (286, 408, 344, 452), BLACK)
    ellipse(d, (296, 414, 314, 428), WHITE)
    # huge open grin with tongue lolling out
    pie(d, (240, 430, 392, 540), 0, 180, (120, 50, 44), OUTLINE, 4)
    ellipse(d, (282, 492, 352, 566), PINK, OUTLINE, 4)
    line(d, [(317, 500), (317, 548)], (220, 110, 125), 4)
    # teeth
    rect(d, (258, 470, 288, 492), WHITE, OUTLINE, 2)
    rect(d, (292, 474, 318, 496), WHITE, OUTLINE, 2)
    # blissful closed eyes (happy arcs) + raised brows
    arc(d, (196, 330, 268, 392), 180, 360, BLACK, 9)
    arc(d, (356, 330, 428, 392), 180, 360, BLACK, 9)
    arc(d, (196, 306, 268, 348), 200, 340, DOG_DARK, 6)
    arc(d, (356, 306, 428, 348), 200, 340, DOG_DARK, 6)
    # rosy cheeks
    ellipse(d, (176, 420, 232, 458), (248, 170, 150))
    ellipse(d, (396, 420, 452, 458), (248, 170, 150))
    # security cap with star badge
    pie(d, (190, 196, 440, 330), 180, 360, CAP, OUTLINE, 4)
    rrect(d, (176, 300, 454, 330), 12, CAP_DARK, OUTLINE, 4)
    cx, cy, r = 315, 258, 20
    star = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        star.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(d, star, BADGE, OUTLINE, 3)

    # ---- the raccoon thief (on the stool, reaching into the jar) ----
    # ringed tail curling behind
    arc(d, (470, 250, 620, 400), 90, 320, RACCOON_DARK, 30)
    arc(d, (492, 272, 598, 378), 90, 320, RACCOON_LIGHT, 12)
    # body leaning toward the jar
    ellipse(d, (540, 240, 730, 410), RACCOON, OUTLINE, 5)
    ellipse(d, (592, 300, 696, 392), RACCOON_LIGHT)
    # hind feet on the stool
    ellipse(d, (556, 380, 620, 412), RACCOON_DARK, OUTLINE, 3)
    ellipse(d, (640, 380, 704, 412), RACCOON_DARK, OUTLINE, 3)
    # one paw deep inside the open cookie jar, other clutching a cookie
    line(d, [(700, 310), (752, 448)], RACCOON, 26)
    ellipse(d, (734, 432, 776, 470), RACCOON_DARK, OUTLINE, 3)
    cookie(d, 756, 478, 22)
    line(d, [(566, 320), (520, 380)], RACCOON, 26)
    cookie(d, 508, 398, 30)
    # head with mask
    ellipse(d, (556, 120, 736, 292), RACCOON, OUTLINE, 5)
    poly(d, [(580, 132), (606, 84), (640, 128)], RACCOON_DARK, OUTLINE, 3)
    poly(d, [(652, 128), (686, 84), (712, 132)], RACCOON_DARK, OUTLINE, 3)
    ellipse(d, (592, 168, 700, 240), MASK)
    # smug half-lidded eyes glancing sideways
    ellipse(d, (610, 188, 640, 214), WHITE)
    ellipse(d, (654, 188, 684, 214), WHITE)
    ellipse(d, (624, 194, 638, 210), BLACK)
    ellipse(d, (668, 194, 682, 210), BLACK)
    line(d, [(606, 186), (644, 192)], MASK, 8)
    line(d, [(650, 192), (688, 186)], MASK, 8)
    # muzzle + stuffed cheeks + sly grin
    ellipse(d, (606, 222, 690, 282), RACCOON_LIGHT, OUTLINE, 3)
    ellipse(d, (576, 226, 622, 268), RACCOON_LIGHT, OUTLINE, 3)
    ellipse(d, (672, 226, 718, 268), RACCOON_LIGHT, OUTLINE, 3)
    ellipse(d, (636, 230, 660, 250), BLACK)
    arc(d, (618, 238, 686, 282), 10, 150, BLACK, 5)
    # a cookie halfway into the stuffed cheek
    cookie(d, 706, 252, 17)
    # cookie crumbs flying
    for (x, y, r) in [(730, 360, 7), (770, 330, 6), (800, 380, 8),
                      (700, 300, 5), (836, 430, 6), (500, 350, 5)]:
        ellipse(d, (x - r, y - r, x + r, y + r), COOKIE, COOKIE_DARK, 2)
    # loot sack by the raccoon's feet
    ellipse(d, (636, 330, 716, 398), (170, 140, 100), OUTLINE, 4)
    cookie(d, 676, 338, 20)
    cookie(d, 652, 352, 16)

    # sparkle of pride around the dog
    for (x, y) in [(120, 220), (520, 180), (96, 420), (540, 300)]:
        line(d, [(x - 16, y), (x + 16, y)], BADGE, 6)
        line(d, [(x, y - 16), (x, y + 16)], BADGE, 6)

    img = img.resize((1024, 1024), Image.LANCZOS)
    return img


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    img = draw_scene()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
