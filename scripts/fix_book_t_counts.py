"""Correct the number of objects in Book T's paintings, by script, from the painting itself.

  python scripts/fix_book_t_counts.py --out DIR            # write every corrected painting as PNG into DIR
  python scripts/fix_book_t_counts.py --out DIR --only wands-04

Image models lose count, so nothing here asks one: a wand already in the painting is cut out along its
own ink outline, turned to its new angle and laid behind the hands and the wands in front. Everything
outside the new wands stays as it was painted. Writes local PNGs only; uploading and the grammar are
separate steps.

  wands-05  one upright and four crossed: painted with two crossed; two more are laid behind them, and
            the four small flames that stood in their place are painted out.
  wands-06  "six wands crossed three and three": painted two and two; one more each way.
  wands-07  six crossed and one upright: painted with two each side above the hands and three below; the
            third is added above.
  wands-04  Book T: "holding four wands or torches crossed ... Above and below are two small flaming
            wands". Painted with two crossed; two more are added inside them, from its own two wands.
  swords-08 four hands with two swords each: painted with one each, and two blades that no hand held. Those
            two are painted out and every hand gets its second blade.
  swords-09 four hands with two each and a fifth with one upright: the two outer hands held one; each gets
            its second. A loose hilt behind the left guard is painted out.
  swords-10 the two crossed swords in the middle had one hand; the other is its mirror image.
  cups-06   seven flowers: the one in the middle, over no cup, is painted out with its stem.
  pentacles-08  "only the four lowest" pentacles are touched by roses: a fifth rose, in the middle, touched
            none. Leaves from the same branch close over its place.
"""
import argparse
import io
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_closing, binary_fill_holes, gaussian_filter, gaussian_filter1d, label, map_coordinates, median_filter

R2 = 'https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev/'


SRC = {
    'wands-04': R2 + 'grammars/1797580334181-dw5i3mzin4a.png',
    'wands-05': R2 + 'flow-image-gen/1797572081603-79tt0oqfsba.png',
    'wands-06': R2 + 'flow-image-gen/1797572079770-3qxttfwkckd.png',
    'wands-07': R2 + 'flow-image-gen/1797572233618-r8ll1ye22pg.png',
    'swords-08': R2 + 'flow-image-gen/1797579806564-u4taa63pasq.png',
    'swords-09': R2 + 'flow-image-gen/1797572417158-lkbq4fpqqyr.png',
    'swords-10': R2 + 'flow-image-gen/1797572445981-fute901l23a.png',
    'cups-06': R2 + 'flow-image-gen/1797571920284-xlssh9gzvam.png',
    'pentacles-08': R2 + 'grammars/1797580289161-nql0yec822p.png',
}


def fetch(url):
    data = subprocess.run(['curl', '-sSfL', '-m', '60', url], capture_output=True, check=True).stdout
    return np.asarray(Image.open(io.BytesIO(data)).convert('RGB')).astype(float)


def sample(img, x, y):
    if img.ndim == 2:
        return map_coordinates(img, [y, x], order=1, mode='constant')
    return np.stack([map_coordinates(img[..., c], [y, x], order=3, mode='nearest') for c in range(3)], -1)


class Wand:
    """Half a wand in the painting, from its tip to where the hands hide it.
    edges: half-widths (towards -s, towards +s) at the tip's knob and at the inner end, outline included."""
    STEP = 0.25
    PAD = 4

    def __init__(self, img, tip, inner, usable, edges=None, outline=None):
        self.img, self.tip = img, np.array(tip, float)
        u = np.array(inner, float) - self.tip
        self.u = u / np.hypot(*u)
        self.v = np.array([-self.u[1], self.u[0]])
        self.usable = usable
        d = np.arange(-20, usable, self.STEP)
        s = np.arange(-25, 25, self.STEP)
        if outline:  # (d, s) points measured by eye, where the sky is as dark as the ink
            self.mask = polygon((len(d), len(s)), [((q + 25) / self.STEP, (p + 20) / self.STEP) for p, q in outline])
            return
        D, S = np.meshgrid(d, s, indexing='ij')
        dark = sample(img, *self.xy(D, S)).mean(-1) < 105
        # the outline may wander from the straight edge by PAD px, by 1.5 px where flames touch it
        t = np.clip((D - 15) / (usable - 15), 0, 1)
        slack = np.where(D < 210, self.PAD, 1.5)
        lo = -(edges[0][0] * (1 - t) + edges[1][0] * t) - slack
        hi = (edges[0][1] * (1 - t) + edges[1][1] * t) + slack
        m = dark & (S > lo) & (S < hi)
        m[-1, :] = (S[-1] > lo[-1] + slack[-1]) & (S[-1] < hi[-1] - slack[-1])  # close the inner end
        m = binary_fill_holes(m)
        lab, _ = label(m)
        m = lab == np.bincount(lab[lab > 0]).argmax()
        # below the knob, run each edge smoothly: flames and embers that touch the outline are not wood
        row = np.arange(len(d))[d > 12]
        first = m[row].argmax(1).astype(float)
        last = m.shape[1] - 1 - m[row][:, ::-1].argmax(1).astype(float)
        first, last = (gaussian_filter1d(median_filter(e, 161, mode='nearest'), 24, mode='nearest') for e in (first, last))
        col = np.arange(m.shape[1])[None]
        self.mask = m.astype(float)
        self.mask[row] = np.clip(np.minimum(col - first[:, None], last[:, None] - col) + 4, 0, 1)

    def xy(self, d, s):
        return (self.tip[0] + d * self.u[0] + s * self.v[0], self.tip[1] + d * self.u[1] + s * self.v[1])

    def draw(self, shape, tip, towards, mirror):
        """(colour, alpha) of this half laid from `tip` in the direction of `towards`."""
        tip, towards = np.array(tip, float), np.array(towards, float)
        u = (towards - tip) / np.hypot(*(towards - tip))
        v = np.array([-u[1], u[0]])
        Y, X = np.mgrid[:shape[0], :shape[1]].astype(float)
        d = (X - tip[0]) * u[0] + (Y - tip[1]) * u[1]
        s = ((X - tip[0]) * v[0] + (Y - tip[1]) * v[1]) * (-1 if mirror else 1)
        end = self.usable - 2
        reach = np.hypot(*(towards - tip))
        on = d < reach
        d = np.where(d > end, 2 * end - d, d)  # past the visible end, run the grain back (the hands cover it)
        a = sample(self.mask, (s + 25) / self.STEP, (d + 20) / self.STEP) * on
        return sample(self.img, *self.xy(d, s)), gaussian_filter(a, 0.45)


def polygon(shape, pts):
    im = Image.new('L', (shape[1] * 4, shape[0] * 4))
    ImageDraw.Draw(im).polygon([(x * 4, y * 4) for x, y in pts], fill=255)
    return np.asarray(im.resize((shape[1], shape[0]), Image.LANCZOS)).astype(float) / 255


def wands_04():
    img = fetch(SRC['wands-04'])
    sh = img.shape[:2]
    tl = Wand(img, (145, 265), (366, 545), 342, ((12.5, 18.5), (9, 16)))
    tr = Wand(img, (683, 265), (460, 545), 342, ((16, 15.5), (14, 10.5)))
    bl = Wand(img, (140, 960), (345, 700), 325, ((17.5, 12.5), (17, 8)))
    br = Wand(img, (686, 960), (480, 700), 325, ((13.5, 17), (8, 17)))
    # the clasped hands, along the outside of their ink outline
    hands = polygon(sh, [(x / 4 + 240, y / 4 + 470) for x, y in [
        (300, 345), (440, 311), (500, 292), (560, 278), (610, 267), (660, 273), (725, 287), (770, 277),
        (810, 270), (850, 279), (900, 298), (960, 322), (1120, 380), (1140, 800), (1100, 855), (1020, 870),
        (1000, 890), (968, 897), (922, 888), (908, 930), (870, 948), (822, 945), (800, 972), (760, 983),
        (700, 978), (660, 968), (640, 986), (600, 995), (556, 968), (530, 951), (478, 938), (456, 888),
        (420, 895), (365, 883), (350, 840)]])
    front = hands
    keep = [w.draw(sh, w.tip, w.tip + w.u * 360, False)[1] for w in (tl, tr, bl, br)]
    for k in keep:
        front = np.maximum(front, k)
    out = img.copy()
    cx, cy, r, a = 413.5, 610, 428, np.radians(20.5)
    dx, dy = r * np.sin(a), r * np.cos(a)
    for w, tip in ((tr, (cx - dx, cy - dy)), (tl, (cx + dx, cy - dy)),
                   (br, (cx - dx, cy + dy)), (bl, (cx + dx, cy + dy))):
        col, al = w.draw(sh, tip, (cx, cy), True)
        al = (al * (1 - front))[..., None]
        out = out * (1 - al) + col * al
    return out


def lay(img, pieces, front):
    """Lay (wand, tip, towards) pieces, mirrored, behind everything in `front`."""
    out = img.copy()
    for w, tip, towards in pieces:
        col, al = w.draw(img.shape[:2], tip, towards, True)
        al = (al * (1 - front))[..., None]
        out = out * (1 - al) + col * al
    return out


def wands_05():
    img = fetch(SRC['wands-05'])
    sh = img.shape[:2]
    tl = Wand(img, (153, 188), (395, 575), 430, outline=[
        (-10.5, 0), (-7.5, -9), (-1, -13.5), (7, -14), (25, -12.5), (55, -11.5), (105, -11), (230, -10), (430, -9.5),
        (430, 18), (230, 19), (105, 19), (42, 19.5), (25, 21), (7, 22.5), (-1, 21), (-7.5, 16.5), (-10.5, 9)])
    tr = Wand(img, (694, 193), (455, 575), 430, outline=[
        (-11, -7), (-7.5, -16), (0, -20), (7, -20.5), (30, -19), (80, -17), (305, -16), (430, -15),
        (430, 13), (205, 12), (80, 11.5), (30, 11.5), (7, 13), (-2.5, 11.5), (-6, 8), (-9, 1)])
    bl = Wand(img, (143, 1072), (385, 700), 425, outline=[
        (-10, -5), (-7.5, -14), (-1, -19), (5, -20.5), (30, -19), (80, -18), (205, -17.5), (425, -17),
        (425, 9), (205, 10), (80, 10.5), (30, 12), (2, 14), (-4, 12), (-9, 5), (-10, 0)])
    br = Wand(img, (700, 1070), (462, 700), 420, outline=[
        (-11, 3), (-7.5, -8), (-1, -14), (5, -15), (30, -14), (80, -12), (205, -11), (420, -9),
        (420, 18), (255, 17.5), (155, 16.5), (55, 17), (7, 18), (-2.5, 17), (-9, 14), (-11, 7)])
    hands = polygon(sh, [(x / 5 + 330, y / 5 + 540) for x, y in [
        (0, 232), (140, 236), (240, 205), (320, 178), (385, 162), (408, 182), (480, 172), (590, 150), (700, 190), (840, 255),
        (1000, 255), (1000, 575), (885, 605), (870, 680), (795, 660), (775, 725), (710, 728), (690, 765), (610, 772),
        (590, 800), (520, 812), (455, 788), (435, 815), (375, 808), (350, 770), (290, 768), (262, 728), (190, 722),
        (155, 655), (70, 665), (40, 590), (0, 570)]])
    front = hands
    for w in (tl, tr, bl, br):
        front = np.maximum(front, w.draw(sh, w.tip, w.tip + w.u * 480, False)[1])
    Y, X = np.mgrid[:sh[0], :sh[1]]
    # the upright, and the sprigs on it
    front = np.maximum(front, ((np.abs(X - 424) < 15.5) & (Y > 120) & (Y < 1150)).astype(float))
    # four small flames stood where the new wands go: painted out first, so no slivers show beside the wood
    dx, dy = X - 424, Y - 640
    gap = (np.abs(dx) < np.abs(dy) * 0.56) & (np.hypot(dx, dy) < 340)
    red = (img[..., 0] - img[..., 1] > 96) & (img[..., 0] > 145)
    flame = binary_closing(red & gap, iterations=4)
    lab, _ = label(flame)
    flame = (gaussian_filter(((lab > 0) & (np.bincount(lab.ravel())[lab] > 30)).astype(float), 5) > 0.03) & gap
    valid = ~(gaussian_filter(flame.astype(float), 1.5) > 0.05) & (front < 0.01) & (gaussian_filter(img.mean(-1), 1) > 75)
    img2 = over(img, (ground(img, valid, 5, (335, 885, 375, 925)), gaussian_filter(flame.astype(float), 0.8)), front)
    c = (424, 640)
    return lay(img2, [(tr, (290, 150), c), (tl, (558, 150), c), (br, (290, 1122), c), (bl, (558, 1122), c)], front)


def wands_06():
    img = fetch(SRC['wands-06'])
    sh = img.shape[:2]
    tl = Wand(img, (85, 235), (345, 545), 372, ((12.5, 20.5), (19, 9.5)))
    tl2 = Wand(img, (203, 138), (365, 500), 350, ((12.5, 20), (17.5, 10)))
    tr2 = Wand(img, (645, 138), (480, 500), 350, ((18, 14), (11, 17.5)))
    tr = Wand(img, (765, 235), (500, 545), 365, ((17.5, 15), (10, 18)))
    bl = Wand(img, (112, 985), (335, 722), 298, ((19, 12.5), (13, 15.5)))
    bl2 = Wand(img, (198, 1100), (375, 745), 345, ((18, 14), (19.5, 9)))
    br = Wand(img, (738, 985), (515, 722), 298, ((12.5, 19), (15.5, 13)))
    br2 = Wand(img, (651, 1100), (474, 745), 345, ((14, 18), (9, 19.5)))
    front = np.zeros(sh)
    for w in (tl, tl2, tr, tr2, bl, bl2, br, br2):
        front = np.maximum(front, w.draw(sh, w.tip, w.tip + w.u * 460, False)[1])
    # the fire burns in front of the wands here, and the hands in front of the fire
    Y, X = np.mgrid[:sh[0], :sh[1]]
    fire = (img[..., 0] - img[..., 2] > 112) & (img[..., 0] > 120) & (np.hypot(X - 424, Y - 640) < 235)
    fire = gaussian_filter(binary_closing(fire, iterations=2).astype(float), 0.5)
    hands = (np.abs(Y - 640) < 78).astype(float)
    front = np.maximum(np.maximum(front, fire), hands)
    c = (424, 640)
    return lay(img, [(tr, (139, 181), c), (tl, (709, 181), c), (br, (147, 1050), c), (bl, (701, 1050), c)], front)


def wands_07():
    img = fetch(SRC['wands-07'])
    sh = img.shape[:2]
    tl = Wand(img, (62, 307), (366, 560), 335, ((18, 22), (7, 17)))
    tl2 = Wand(img, (162, 210), (385, 570), 365, ((20, 19), (17, 9)))
    tr2 = Wand(img, (690, 210), (465, 570), 365, ((17, 21), (11, 16)))
    tr = Wand(img, (790, 307), (485, 560), 335, ((21, 18.5), (19, 8)))
    hands = polygon(sh, [(x / 4 + 280, y / 4 + 520) for x, y in [
        (100, 372), (165, 368), (270, 300), (360, 260), (390, 250), (450, 262), (545, 290), (588, 325), (640, 262),
        (700, 258), (820, 248), (860, 262), (1040, 365), (1120, 362), (1120, 600), (100, 600)]])
    front = hands
    for w in (tl, tl2, tr, tr2):
        front = np.maximum(front, w.draw(sh, w.tip, w.tip + w.u * 480, False)[1])
    c = (424, 620)
    return lay(img, [(tr, (107, 253), c), (tl, (741, 253), c)], front)


def cut(img, src, dst, pts, mirror=False, feather=0.45):
    """(colour, alpha): the polygon `pts` of the painting, moved so that the axis src -> dst.
    src and dst are ((x, y), (x, y)); lengths scale along with the axis."""
    (a0, a1), (b0, b1) = [tuple(np.array(p, float) for p in q) for q in (src, dst)]
    ua, ub = a1 - a0, b1 - b0
    k = np.hypot(*ua) / np.hypot(*ub)
    ua, ub = ua / np.hypot(*ua), ub / np.hypot(*ub)
    va, vb = np.array([-ua[1], ua[0]]), np.array([-ub[1], ub[0]])
    Y, X = np.mgrid[:img.shape[0], :img.shape[1]].astype(float)
    d = ((X - b0[0]) * ub[0] + (Y - b0[1]) * ub[1]) * k
    c = ((X - b0[0]) * vb[0] + (Y - b0[1]) * vb[1]) * k * (-1 if mirror else 1)
    x, y = a0[0] + d * ua[0] + c * va[0], a0[1] + d * ua[1] + c * va[1]
    return sample(img, x, y), gaussian_filter(sample(polygon(img.shape[:2], pts), x, y), feather)


def over(out, piece, front=0.0):
    al = (piece[1] * (1 - front))[..., None]
    return out * (1 - al) + piece[0] * al


def ground(img, valid, sigma, clean):
    """The empty ground (sky, field) carried across whatever is not `valid`, with the painting's own grain,
    taken from the clean patch (x0, y0, x1, y1)."""
    num, den = 0, 0
    for k, weight in ((1, 1), (2, 1e-2), (5, 1e-4)):  # the wider looks only count where the near one sees nothing
        den = den + weight * gaussian_filter(valid.astype(float), sigma * k)
        num = num + weight * np.stack([gaussian_filter(img[..., c] * valid, sigma * k) for c in range(3)], -1)
    base = num / (den[..., None] + 1e-12)
    x0, y0, x1, y1 = clean
    g = (img - np.stack([gaussian_filter(img[..., c], 3) for c in range(3)], -1))[y0:y1, x0:x1]
    g = np.concatenate([np.concatenate([g, g[:, ::-1]], 1), np.concatenate([g[::-1], g[::-1, ::-1]], 1)], 0)
    Y, X = np.mgrid[:img.shape[0], :img.shape[1]]
    return base + g[Y % g.shape[0], X % g.shape[1]]


def zoomed(ox, oy, k):
    return lambda *pts: [(x / k + ox, y / k + oy) for x, y in pts]


def flip_x(pts, total):
    return [(total - x, y) for x, y in pts]


def swords_08():
    img = fetch(SRC['swords-08'])
    sh = img.shape[:2]
    z = zoomed(0, 120, 1.3)
    Y, X = np.mgrid[:sh[0], :sh[1]].astype(float)
    out = img.copy()
    # the two outermost blades belong to no hand: painted out with the sky on either side of them
    for pts, n in ((z((514, 0), (0, 846), (0, 996), (541, 40), (541, 0)), (-0.857, -0.516)),
                   (z((588, 0), (1106, 834), (1106, 1014), (563, 40), (563, 0)), (0.857, -0.516))):
        mask = gaussian_filter(polygon(sh, pts), 1.2)
        far = []
        for p0, p1 in ((pts[0], pts[1]), (pts[3], pts[2])):  # distance to the strip's outer and inner edge
            e = np.array(p1) - np.array(p0)
            far.append(np.abs((X - p0[0]) * e[1] - (Y - p0[1]) * e[0]) / np.hypot(*e))
        wide = far[0] + far[1] + 6
        t = np.clip(far[0] / (far[0] + far[1] + 1e-6), 0, 1)
        t = t * t * (3 - 2 * t) * np.clip((Y - 500) / 90, 0, 1)
        edge = X if n[0] < 0 else sh[1] - 1 - X
        t = np.maximum(t, np.clip((wide * 0.857 + 12 - edge) / 12, 0, 1))  # nothing to copy from past the border
        side = [np.stack([map_coordinates(img[..., c], [Y + k * n[1] * wide, X + k * n[0] * wide], order=1, mode='mirror')
                          for c in range(3)], -1) for k in (1, -1)]
        out = over(out, (side[0] * (1 - t[..., None]) + side[1] * t[..., None], mask))
    guards = np.zeros(sh)
    for g in (((88, 1152), (140, 1174), (190, 1179), (232, 1189), (229, 1233), (180, 1223), (130, 1214), (80, 1191)),
              ((249, 1236), (290, 1249), (350, 1249), (398, 1244), (398, 1296), (330, 1301), (246, 1281)),
              ((706, 1244), (760, 1251), (810, 1247), (858, 1236), (861, 1286), (770, 1301), (707, 1296)),
              ((872, 1189), (925, 1179), (965, 1169), (1015, 1152), (1023, 1191), (975, 1216), (920, 1226), (877, 1233))):
        guards = np.maximum(guards, polygon(sh, z(*g)))
    # every new blade is a copy of the inner blade on its own side; each hand then holds two
    for tip, base, hw, lays in (
            ((543, 18), (332, 1245), ((-13, 14.5), (-12.5, 18.7), (-11, 22.5)),
             (((509, 24), (120, 1180)), ((518, 20), (163, 1196)), ((534, 18), (286, 1262)), ((543, 18), (332, 1262)))),
            ((561, 18), (783, 1245), ((-12, 14.5), (-13, 17.5), (-13.5, 20)),
             (((595, 24), (984, 1180)), ((586, 20), (941, 1196)), ((570, 18), (829, 1262)), ((561, 18), (783, 1262))))):
        (a,), (b,) = z(tip), z(base)
        a, b = np.array(a), np.array(b)
        ua = (b - a) / np.hypot(*(b - a))
        v = np.array([-ua[1], ua[0]])
        L = np.hypot(*(b - a)) - 4
        shape = [(0, -1), (18, hw[0][0] * .45), (50, hw[0][0] * .8), (100, hw[0][0]), (450, hw[1][0]), (L, hw[2][0]),
                 (L, hw[2][1]), (450, hw[1][1]), (100, hw[0][1]), (50, hw[0][1] * .8), (18, hw[0][1] * .45), (0, 1)]
        pts = [tuple(a + ua * d + v * c) for d, c in shape]
        for t2, b2 in lays:
            out = over(out, cut(img, (a, a + ua * L), (z(t2)[0], z(b2)[0]), pts), guards)
    return out


def swords_09():
    img = fetch(SRC['swords-09'])
    sh = img.shape[:2]
    z, zb = zoomed(0, 380, 1.7), zoomed(340, 70, 2.4)
    total = 1448 / 1.7
    blade = zb((201, 30), (188, 70), (177, 140), (170, 400), (167, 800), (163, 1200), (185, 1196), (204, 1172),
               (222, 1193), (241, 1200), (236, 800), (231, 400), (225, 140), (214, 70))
    axis = (zb((201, 31))[0], zb((203, 1180))[0])
    guard = z((163, 590), (185, 583), (203, 603), (214, 626), (240, 631), (262, 613), (282, 640), (350, 653),
              (352, 690), (250, 682), (168, 626))
    near = z((244, 612), (300, 662), (400, 372), (418, 330), (512, 0), (494, 0), (480, 40), (355, 340))
    # a loose hilt floats behind the left guard: covered with the same patch of sky from the right side
    Y, X = np.mgrid[:sh[0], :sh[1]].astype(float)
    hole = polygon(sh, z((170, 470), (212, 470), (262, 606), (240, 634), (212, 626), (192, 575), (172, 552)))
    out = over(img, (sample(img, total - X, Y), gaussian_filter(hole, 1.2) * (1 - polygon(sh, guard))))
    for side in (0, 1):
        f = (lambda p: flip_x(p, total)) if side else (lambda p: p)
        front = np.maximum(polygon(sh, f(guard)), polygon(sh, f(near)))
        dst = f([(97, 338), (139, 748)])
        out = over(out, cut(img, axis, dst, blade, mirror=bool(side)), front)
    return out


def swords_10():
    img = fetch(SRC['swords-10'])
    sh = img.shape[:2]
    z = zoomed(200, 60, 2.2)
    total = 2 * (494.5 / 2.2 + 200)
    hand = z((283, 712), (290, 701), (305, 699), (318, 714), (340, 717), (386, 742), (403, 822), (441, 861),
             (497, 914), (478, 928), (458, 962), (440, 974), (411, 984), (389, 951), (340, 882), (294, 851), (284, 832),
             (270, 824), (246, 806), (244, 785), (256, 765), (256, 750), (266, 734))
    Y, X = np.mgrid[:sh[0], :sh[1]].astype(float)
    m = np.clip(gaussian_filter(polygon(sh, flip_x(hand, total)), 1) * 3.5, 0, 1)  # a pixel wider, for the ink line
    # the same soft light round it as round the painted hand
    halo = np.clip(gaussian_filter(m, 9) * 1.1, 0, 1)[..., None] * 0.45
    halo = halo * (img[..., :1] > 120)
    out = img + (np.array([250, 170, 140.0]) - img) * halo
    return over(out, (sample(img, total - X, Y), gaussian_filter(m, 0.45)))


def cups_06():
    img = fetch(SRC['cups-06'])
    sh = img.shape[:2]
    z, zb = zoomed(300, 40, 1.9), zoomed(385, 480, 5)
    flower = z((56, 165), (105, 160), (98, 78), (165, 56), (236, 48), (310, 60), (372, 86), (370, 138), (414, 148),
               (398, 192), (354, 222), (376, 255), (352, 296), (255, 290), (255, 380), (215, 380), (215, 290),
               (118, 297), (100, 262), (100, 240))
    stem = z((217, 260), (255, 260), (253, 830), (219, 830))
    low = zb((160, -60), (161, 100), (170, 330), (176, 480), (176, 1840), (222, 1890), (219, 700), (220, 480), (225, 330),
             (236, 100), (238, -60))
    hole = np.maximum(polygon(sh, flower), polygon(sh, stem))
    ink = gaussian_filter((gaussian_filter(img, (1, 1, 0)).mean(-1) < 150).astype(float), 2) > 0.02
    valid = ~ink & (gaussian_filter(hole, 2) < 0.02) & (gaussian_filter(polygon(sh, low), 2) < 0.02)
    sky = ground(img, valid, 11, (520, 250, 600, 330))
    out = over(img, (sky, gaussian_filter(hole, 0.8)))
    # lower down the stem runs between its neighbours: their ink lines stay, and the sky shows between them
    return over(out, (sky, gaussian_filter(polygon(sh, low), 0.4)))


def pentacles_08():
    img = fetch(SRC['pentacles-08'])
    sh = img.shape[:2]
    z = zoomed(240, 120, 2)
    rose = z((338, 1122), (344, 1088), (400, 1074), (440, 1060), (500, 1065), (530, 1092), (556, 1110), (566, 1140),
             (556, 1190), (556, 1240), (515, 1268), (450, 1276), (395, 1262), (355, 1235), (342, 1165))
    field = np.abs(gaussian_filter(img, (1, 1, 0)) - np.array([178, 160, 92.0])).max(-1) < 26
    valid = (gaussian_filter((~field).astype(float), 1.5) < 0.1) & (gaussian_filter(polygon(sh, rose), 2) < 0.02)
    out = over(img, (ground(img, valid, 12, (447, 568, 472, 596)), gaussian_filter(polygon(sh, rose), 0.6)))
    # the branch goes on where the rose was, and leaves from higher up the same branch close round it
    twig = z((283, 480), (303, 480), (304, 560), (322, 578), (305, 592), (306, 640), (322, 690), (300, 690), (284, 600),
             (284, 540), (268, 526), (284, 515))
    out = over(out, cut(img, z((293, 482), (311, 690)), z((388, 1062), (437, 1290)), twig))
    up = z((447, 28), (466, 70), (492, 105), (499, 130), (487, 162), (458, 188), (424, 167), (410, 130), (416, 95), (433, 65))
    side = z((634, 36), (620, 95), (590, 145), (545, 168), (502, 166), (500, 130), (522, 85), (570, 52))
    grow = lambda q: [tuple(np.mean(q, 0) + (np.array(p) - np.mean(q, 0)) * 1.07) for p in q]
    up = grow(up)
    for pts, src, dst, m in (
            (side, ((504, 165), (632, 38)), ((432, 1200), (286, 1155)), True),
            (side, ((504, 165), (632, 38)), ((432, 1210), (562, 1098)), False),
            (up, ((458, 186), (447, 30)), ((432, 1205), (300, 1300)), False),
            (up, ((458, 186), (447, 30)), ((436, 1205), (632, 1232)), True),
            (up, ((458, 186), (447, 30)), ((432, 1215), (432, 1012)), False)):
        out = over(out, cut(img, z(*src), z(*dst), pts, mirror=m))
    return out


CARDS = {'wands-04': wands_04, 'wands-05': wands_05, 'wands-06': wands_06, 'wands-07': wands_07,
         'swords-08': swords_08, 'swords-09': swords_09, 'swords-10': swords_10,
         'cups-06': cups_06, 'pentacles-08': pentacles_08}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--out', required=True)
    p.add_argument('--only', default='')
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for c in (a.only.split(',') if a.only else CARDS):
        f = os.path.join(a.out, c + '-painting-counted.png')
        Image.fromarray(CARDS[c]().round().clip(0, 255).astype('uint8')).save(f)
        print(f)


if __name__ == '__main__':
    main()
