#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast — make.fun bounty entry.

Renders one finished plate, the "Golden Dome", as a 1024x1024 PNG using
pure-Python procedural drawing (stdlib only, no network, no fetched photos,
no AI image generation at runtime).

The dish: a dome of egg-fried rice on a cream plate. One egg does three
jobs, all visible in the picture — it coats every grain of rice golden,
it crowns the dome as a fried egg with a runny yolk, and its white crisps
into lace chips at the base. A river of yolk runs down the dome; spring
onion, chilli and sesame are the only pantry garnish. Warm light from the
top left, visible steam, tight top-down crop, plate filling the frame.

Deterministic: fixed seed, no clock, no environment input, so two runs
write byte-identical output.
"""

import math
import os
import random
import struct
import zlib

W = H = 1024
SEED = 20261206
OUT_PATH = "/output/entry.png"

rng = random.Random(SEED)
buf = bytearray(W * H * 3)


# ---------------------------------------------------------------- pixels
def _idx(x, y):
    return (y * W + x) * 3


def set_px(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = _idx(x, y)
        buf[i], buf[i + 1], buf[i + 2] = rgb


def blend_px(x, y, rgb, a):
    """Blend rgb over the pixel with alpha a in [0, 1]."""
    if 0 <= x < W and 0 <= y < H and a > 0.0:
        i = _idx(x, y)
        ia = 1.0 - a
        buf[i] = int(rgb[0] * a + buf[i] * ia)
        buf[i + 1] = int(rgb[1] * a + buf[i + 1] * ia)
        buf[i + 2] = int(rgb[2] * a + buf[i + 2] * ia)


def hline(y, x0, x1, rgb):
    if y < 0 or y >= H:
        return
    x0 = max(0, x0)
    x1 = min(W - 1, x1)
    if x1 < x0:
        return
    i = _idx(x0, y)
    r, g, b = rgb
    for x in range(x0, x1 + 1):
        buf[i], buf[i + 1], buf[i + 2] = r, g, b
        i += 3


def hline_blend(y, x0, x1, rgb, a):
    if y < 0 or y >= H or a <= 0.0:
        return
    x0 = max(0, x0)
    x1 = min(W - 1, x1)
    if x1 < x0:
        return
    ia = 1.0 - a
    r, g, b = rgb
    i = _idx(x0, y)
    for _ in range(x0, x1 + 1):
        buf[i] = int(r * a + buf[i] * ia)
        buf[i + 1] = int(g * a + buf[i + 1] * ia)
        buf[i + 2] = int(b * a + buf[i + 2] * ia)
        i += 3


def fill_ellipse(cx, cy, rx, ry, rgb):
    for dy in range(-ry, ry + 1):
        t = 1.0 - (dy * dy) / float(ry * ry)
        if t < 0.0:
            continue
        dx = int(rx * math.sqrt(t))
        hline(cy + dy, cx - dx, cx + dx, rgb)


def fill_ellipse_blend(cx, cy, rx, ry, rgb, a):
    for dy in range(-ry, ry + 1):
        t = 1.0 - (dy * dy) / float(ry * ry)
        if t < 0.0:
            continue
        dx = int(rx * math.sqrt(t))
        hline_blend(cy + dy, cx - dx, cx + dx, rgb, a)


def lerp(c1, c2, t):
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def clamp01(v):
    return 0.0 if v < 0.0 else 1.0 if v > 1.0 else v


# ------------------------------------------------------------------ table
def draw_table():
    top = (107, 74, 47)
    bottom = (74, 47, 29)
    for y in range(H):
        t = y / float(H - 1)
        hline(y, 0, W - 1, lerp(top, bottom, t))
    # plank seams
    for sy in (178, 418, 702, 938):
        hline_blend(sy, 0, W - 1, (52, 32, 18), 0.55)
        hline_blend(sy + 1, 0, W - 1, (140, 100, 62), 0.25)
    # wood grain streaks
    for _ in range(260):
        gx = rng.randrange(0, W)
        gy = rng.randrange(0, H)
        gl = rng.randrange(40, 180)
        dark = rng.random() < 0.6
        col = (58, 36, 20) if dark else (150, 108, 66)
        hline_blend(gy, gx, min(W - 1, gx + gl), col, rng.uniform(0.05, 0.16))


# ------------------------------------------------------------------ plate
def draw_plate():
    # soft drop shadow, offset down-right
    fill_ellipse_blend(556, 596, 478, 452, (30, 16, 8), 0.35)
    fill_ellipse_blend(548, 588, 470, 446, (30, 16, 8), 0.25)
    # plate body
    fill_ellipse(512, 540, 492, 486, (233, 220, 196))
    # rim ring
    fill_ellipse(512, 540, 452, 446, (247, 239, 221))
    # inner well, slightly warmer
    fill_ellipse(512, 540, 428, 422, (250, 243, 228))
    # rim highlight, top-left arc
    for k in range(60):
        ang = math.pi * (1.05 + 0.55 * k / 59.0)
        x = int(512 + 470 * math.cos(ang))
        y = int(540 + 464 * math.sin(ang))
        fill_ellipse_blend(x, y, 10, 6, (255, 250, 235), 0.20)


# ------------------------------------------------------------------- dome
def draw_dome():
    cx, cy, rx, ry = 512, 566, 356, 312
    # base mound with a vertical golden gradient, baked row by row
    top_col = (232, 178, 62)
    mid_col = (214, 154, 44)
    bot_col = (172, 114, 28)
    for dy in range(-ry, ry + 1):
        t = 1.0 - (dy * dy) / float(ry * ry)
        if t < 0.0:
            continue
        dx = int(rx * math.sqrt(t))
        v = (dy + ry) / float(2 * ry)  # 0 top -> 1 bottom
        if v < 0.5:
            col = lerp(top_col, mid_col, v * 2.0)
        else:
            col = lerp(mid_col, bot_col, (v - 0.5) * 2.0)
        hline(cy + dy, cx - dx, cx + dx, col)
    # radial shading: darken the rim, lift the top-left light
    for y in range(cy - ry, cy + ry + 1):
        if y < 0 or y >= H:
            continue
        ny = (y - cy) / float(ry)
        half = rx * math.sqrt(max(0.0, 1.0 - ny * ny))
        x0 = int(cx - half)
        x1 = int(cx + half)
        for x in range(max(0, x0), min(W - 1, x1) + 1):
            nx = (x - cx) / float(rx)
            d2 = nx * nx + ny * ny
            if d2 > 1.0:
                continue
            i = _idx(x, y)
            # rim darkening
            rim = clamp01((d2 - 0.55) / 0.45)
            f = 1.0 - 0.30 * rim * rim
            # warm light from the top-left
            light = clamp01(0.5 - (nx + ny) * 0.45)
            f *= 1.0 + 0.14 * light
            buf[i] = min(255, int(buf[i] * f))
            buf[i + 1] = min(255, int(buf[i + 1] * f))
            buf[i + 2] = min(255, int(buf[i + 2] * f))


GRAIN_COLS = [
    (232, 178, 60), (242, 193, 78), (217, 154, 43), (201, 138, 31),
    (247, 215, 116), (185, 122, 26), (238, 186, 70), (226, 168, 52),
]


def draw_grains():
    cx, cy, rx, ry = 512, 566, 354, 310
    for _ in range(6000):
        # uniform-ish point inside the dome ellipse
        ang = rng.uniform(0.0, 2.0 * math.pi)
        rr = math.sqrt(rng.random())
        gx = int(cx + rx * rr * math.cos(ang) * 0.97)
        gy = int(cy + ry * rr * math.sin(ang) * 0.97)
        # keep grains off the fried egg's seat
        if (gx - 512) ** 2 / 175.0 ** 2 + (gy - 428) ** 2 / 168.0 ** 2 < 1.0:
            continue
        col = GRAIN_COLS[rng.randrange(len(GRAIN_COLS))]
        grx = rng.randint(3, 6)
        gry = rng.randint(2, 4)
        fill_ellipse(gx, gy, grx, gry, col)
        # tiny bright top on some grains for gloss
        if rng.random() < 0.25:
            set_px(gx - 1, gy - 1, (255, 228, 150))


def draw_toasted_spots():
    for _ in range(26):
        ang = rng.uniform(0.0, 2.0 * math.pi)
        rr = 0.55 + 0.45 * rng.random()
        gx = int(512 + 344 * rr * math.cos(ang))
        gy = int(566 + 300 * rr * math.sin(ang))
        if (gx - 512) ** 2 / 180.0 ** 2 + (gy - 428) ** 2 / 172.0 ** 2 < 1.0:
            continue
        fill_ellipse_blend(gx, gy, rng.randint(4, 9), rng.randint(3, 6),
                            (146, 92, 20), rng.uniform(0.25, 0.5))


# -------------------------------------------------------------- lace chips
def draw_lace():
    # crispy egg-white lace chips at the dome base: golden arcs of dots
    arcs = [
        (288, 818, 110, -0.6, 1.0),
        (738, 818, 110, 2.1, 3.7),
        (512, 862, 135, 1.0, 2.1),
    ]
    for (ax, ay, rad, a0, a1) in arcs:
        steps = 34
        for k in range(steps + 1):
            ang = a0 + (a1 - a0) * k / float(steps)
            x = int(ax + rad * math.cos(ang))
            y = int(ay + rad * 0.45 * math.sin(ang))
            r = rng.randint(4, 9)
            col = (198, 138, 40) if rng.random() < 0.5 else (224, 164, 62)
            fill_ellipse(x, y, r, max(2, r - 2), col)
            if rng.random() < 0.4:
                fill_ellipse(x + 3, y + 2, 2, 2, (150, 96, 22))


# -------------------------------------------------------------- fried egg
def _white_radius(theta):
    return 1.0 + 0.07 * math.sin(5.0 * theta + 0.8) \
        + 0.05 * math.sin(9.0 * theta + 2.1) \
        + 0.03 * math.sin(13.0 * theta + 4.4)


def draw_fried_egg():
    cx, cy, base_r = 512, 428, 158
    # white, noisy lacy edge, crisped golden rim
    for y in range(cy - base_r - 12, cy + base_r + 12):
        if y < 0 or y >= H:
            continue
        for x in range(cx - base_r - 12, cx + base_r + 12):
            if x < 0 or x >= W:
                continue
            dx, dy = x - cx, y - cy
            dist = math.hypot(dx, dy)
            if dist < 1.0:
                dist = 1.0
            theta = math.atan2(dy, dx)
            edge = base_r * _white_radius(theta)
            t = dist / edge
            if t > 1.0:
                continue
            i = _idx(x, y)
            if t > 0.90:
                # crisped golden lace rim
                col = lerp((232, 196, 120), (190, 138, 58), (t - 0.90) * 10.0)
                buf[i], buf[i + 1], buf[i + 2] = col
            else:
                # white, shaded: brighter top-left, faintly golden low-right
                shade = 1.0 - 0.10 * clamp01((dx + dy) / 260.0)
                shade *= 1.0 + 0.06 * clamp01(-(dx + dy) / 260.0)
                buf[i] = min(255, int(253 * shade))
                buf[i + 1] = min(255, int(246 * shade))
                buf[i + 2] = min(255, int(227 * shade))
    # yolk: radial gradient, bright glossy heart to deep amber edge
    yx, yy, yr = 512, 428, 94
    for y in range(yy - yr, yy + yr + 1):
        for x in range(yx - yr, yx + yr + 1):
            dx, dy = x - yx, y - yy
            d = math.hypot(dx, dy) / float(yr)
            if d > 1.0:
                continue
            if d < 0.30:
                col = lerp((255, 190, 40), (248, 152, 12), d / 0.30)
            elif d < 0.70:
                col = lerp((248, 152, 12), (238, 128, 8), (d - 0.30) / 0.40)
            else:
                col = lerp((238, 128, 8), (214, 104, 6), (d - 0.70) / 0.30)
            set_px(x, y, col)
    # glossy highlight on the yolk, top-left
    fill_ellipse_blend(482, 396, 30, 17, (255, 214, 120), 0.55)
    fill_ellipse_blend(476, 392, 14, 8, (255, 236, 180), 0.6)
    # thin bright rim where yolk meets white
    for k in range(48):
        ang = math.pi * (-0.85 + 1.35 * k / 47.0)
        x = int(yx + (yr - 2) * math.cos(ang))
        y = int(yy + (yr - 2) * math.sin(ang))
        fill_ellipse_blend(x, y, 4, 3, (255, 196, 90), 0.5)


def draw_yolk_river():
    # A runny yolk drip, not a stick: wide where it leaves the yolk,
    # meandering as it falls, tapering into a pool on the dome. A second,
    # shorter drip escapes to the left for a natural broken-yolk read.
    _river((512, 512), (540, 610), (586, 716), 30, 9)
    _river((474, 502), (438, 566), (420, 622), 11, 4)


def _river(p0, p1, p2, r0, r1):
    steps = 52
    prev = None
    for k in range(steps + 1):
        t = k / float(steps)
        bx = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        by = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        # gentle meander so the drip reads as liquid, not a rod
        mx = int(bx + 9.0 * math.sin(t * 5.2 + 0.7) * math.sin(t * math.pi))
        my = int(by)
        r = int(r0 + (r1 - r0) * t)
        col = lerp((248, 152, 12), (228, 116, 8), t)
        fill_ellipse(mx, my, r, r, col)
        if prev is not None:
            px, py = (mx + prev[0]) // 2, (my + prev[1]) // 2
            fill_ellipse(px, py, r, r, col)
        prev = (mx, my)
    # glossy centre line along the drip
    for k in range(26):
        t = 0.08 + 0.8 * k / 25.0
        bx = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        by = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        mx = int(bx + 9.0 * math.sin(t * 5.2 + 0.7) * math.sin(t * math.pi))
        fill_ellipse_blend(mx - 5, int(by), 3, 5, (255, 205, 120), 0.55)
    # No round pool at the end: the taper alone is the drip's tip, so the
    # yolk reads as liquid running into the rice, not as a foot or a knob.


# ----------------------------------------------------------------- garnish
def draw_garnish():
    cx, cy, rx, ry = 512, 566, 346, 302
    greens = [(63, 122, 46), (106, 168, 79), (46, 96, 34)]
    for _ in range(46):
        ang = rng.uniform(0.0, 2.0 * math.pi)
        rr = math.sqrt(rng.random())
        gx = int(cx + rx * rr * math.cos(ang))
        gy = int(cy + ry * rr * math.sin(ang))
        if (gx - 512) ** 2 / 178.0 ** 2 + (gy - 428) ** 2 / 170.0 ** 2 < 1.0:
            continue
        fill_ellipse(gx, gy, rng.randint(4, 7), rng.randint(2, 3),
                     greens[rng.randrange(len(greens))])
    # red chilli slivers
    for _ in range(12):
        ang = rng.uniform(0.0, 2.0 * math.pi)
        rr = math.sqrt(rng.random())
        gx = int(cx + rx * rr * math.cos(ang))
        gy = int(cy + ry * rr * math.sin(ang))
        if (gx - 512) ** 2 / 178.0 ** 2 + (gy - 428) ** 2 / 170.0 ** 2 < 1.0:
            continue
        fill_ellipse(gx, gy, rng.randint(6, 9), rng.randint(1, 2), (192, 57, 43))
    # sesame seeds
    for _ in range(30):
        ang = rng.uniform(0.0, 2.0 * math.pi)
        rr = math.sqrt(rng.random())
        gx = int(cx + rx * rr * math.cos(ang))
        gy = int(cy + ry * rr * math.sin(ang))
        if (gx - 512) ** 2 / 178.0 ** 2 + (gy - 428) ** 2 / 170.0 ** 2 < 1.0:
            continue
        fill_ellipse(gx, gy, 3, 2, (245, 230, 200))


# ------------------------------------------------------------------- steam
def draw_steam():
    for base_x, phase, amp in ((452, 0.0, 16), (498, 1.4, 20),
                               (546, 2.6, 18), (592, 0.9, 14)):
        for y in range(118, 336):
            rise = (336 - y) / 218.0  # 0 at the egg -> 1 at the top
            x = int(base_x + amp * math.sin((336 - y) / 55.0 + phase)
                    + 10 * rise * math.sin((336 - y) / 23.0 + phase * 2.0))
            a = 0.22 * (1.0 - rise) * (0.7 + 0.3 * math.sin(y / 9.0 + phase))
            hline_blend(y, x - 4, x + 4, (255, 250, 240), a)
            hline_blend(y, x - 2, x + 2, (255, 252, 246), a * 0.8)


# ------------------------------------------------------------ corner shade
def draw_corners():
    for (ccx, ccy) in ((0, 0), (W, 0), (0, H), (W, H)):
        fill_ellipse_blend(ccx, ccy, 240, 240, (24, 12, 6), 0.05)


def render():
    draw_table()
    draw_plate()
    draw_dome()
    draw_grains()
    draw_toasted_spots()
    draw_lace()
    draw_fried_egg()
    draw_yolk_river()
    draw_garnish()
    draw_steam()
    draw_corners()


# --------------------------------------------------------------------- png
def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter: none
        raw += buf[y * W * 3:(y + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(ctype, data):
        c = ctype + data
        return struct.pack(">I", len(data)) + c + struct.pack(
            ">I", zlib.crc32(c) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    render()
    size = write_png(OUT_PATH)
    print("wrote %s (%d bytes)" % (OUT_PATH, size))


if __name__ == "__main__":
    main()
