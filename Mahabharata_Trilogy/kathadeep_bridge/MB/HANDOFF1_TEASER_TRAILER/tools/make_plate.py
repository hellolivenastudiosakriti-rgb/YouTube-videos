#!/usr/bin/env python3
"""make_plate.py: the ember plate TT-GFX-01 (behind every card and the title), made by code: no AI, no credits, no network.
id: HT1-TOOL-PLATE · version: 1.1 · date: 2026-12-06 · status: READY

Needs Python 3.9+, numpy and ffmpeg on PATH. The same seed always gives the same file. About a minute for 14 s.
  python make_plate.py --out ..\\media\\plate\\TT-GFX-01.mp4            (1920x1080, 24 fps, 14 s)
  python make_plate.py --out plate_9x16.mp4 --w 1080 --h 1920          (a native 9:16 plate for the reels)
  python make_plate.py --still check.png --at 6.0                       (one frame, to look at)

Design (assets.csv GFX_PLATE, B59): a black void with slow molten-gold embers, glittering gold dust and thin smoke drifting
upward, one slow horizontal amber flare crossing the centre once; the centre of the frame stays open for the type.
The Brain's copy is in MB/PACK/plate/ (B67); build_edit.py takes it when media\\plate\\ has none.
"""
import argparse, math, subprocess, sys
from pathlib import Path

import numpy as np


def smooth_noise(rng, h, w, passes=3):
    a = rng.random((h, w)).astype(np.float32)
    for _ in range(passes):   # a cheap separable blur, wrapping at the edges
        a = (np.roll(a, 1, 0) + a * 2 + np.roll(a, -1, 0)) / 4
        a = (np.roll(a, 1, 1) + a * 2 + np.roll(a, -1, 1)) / 4
    a -= a.min()
    return a / max(1e-6, a.max())


class Bilinear:
    """Upsample a small field to the frame size; index arrays are computed once."""
    def __init__(self, sh, sw, H, W):
        y = np.linspace(0, sh - 1.001, H); x = np.linspace(0, sw - 1.001, W)
        self.y0 = y.astype(int); self.wy = (y - self.y0).astype(np.float32)[:, None]
        self.x0 = x.astype(int); self.wx = (x - self.x0).astype(np.float32)[None, :]

    def __call__(self, a):
        r = a[self.y0] * (1 - self.wy) + a[self.y0 + 1] * self.wy
        return r[:, self.x0] * (1 - self.wx) + r[:, self.x0 + 1] * self.wx


class Plate:
    def __init__(self, W, H, fps, sec, seed):
        self.W, self.H, self.fps, self.sec = W, H, fps, sec
        rng = np.random.default_rng(seed)
        s = min(W, H) / 1080.0   # every size in pixels is given for 1080 and scaled
        self.s = s
        # smoke: two slow noise fields scrolled upward at different speeds
        self.sm = [smooth_noise(rng, 40, 64, 3), smooth_noise(rng, 40, 64, 2), smooth_noise(rng, 80, 128, 2)]
        self.up = Bilinear(20, 32, H, W)
        self.up2 = Bilinear(40, 64, H, W)
        self.glow = smooth_noise(rng, 8, 64, 2)   # the fire below the frame flickers along its width
        yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
        xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
        self.smoke_mask = (0.25 + 0.75 * yy ** 1.6) * (0.75 + 0.25 * np.cos((xx - 0.5) * math.pi))   # thicker low down
        r2 = ((xx - 0.5) / 0.62) ** 2 + ((yy - 0.5) / 0.62) ** 2
        self.vig = np.clip(1.0 - 0.55 * r2, 0.25, 1.0).astype(np.float32)[..., None]
        # embers: far (small, sharp, slow) to near (large, soft, faster); a few out-of-focus ones close to the lens
        n = int(330 * W * H / (1920 * 1080)) + 40
        depth = rng.random(n) ** 1.5
        self.e = dict(x=rng.random(n) * W, y=rng.random(n) * (H + 240 * s), v=(28 + 95 * depth) * s,
                      amp=(4 + 34 * rng.random(n)) * s, f=0.08 + 0.35 * rng.random(n), ph=rng.random(n) * 6.283,
                      drift=(rng.random(n) - 0.45) * 14 * s, sig=(0.8 + 2.8 * depth) * s, b=0.4 + 0.6 * rng.random(n),
                      fl=1.5 + 5 * rng.random(n), hot=rng.random(n))
        nb = 12
        self.bokeh = dict(x=rng.random(nb) * W, y=rng.random(nb) * (H + 400 * s), v=(130 + 60 * rng.random(nb)) * s,
                          sig=(12 + 16 * rng.random(nb)) * s, b=0.10 + 0.12 * rng.random(nb), ph=rng.random(nb) * 6.283)
        # gold dust: tiny specks that glint now and then
        nd = int(900 * W * H / (1920 * 1080))
        self.d = dict(x=rng.random(nd) * W, y=rng.random(nd) * H, v=(6 + 18 * rng.random(nd)) * s, f=0.15 + 0.6 * rng.random(nd),
                      ph=rng.random(nd) * 6.283, b=0.25 + 0.75 * rng.random(nd), sx=(rng.random(nd) - 0.5) * 8 * s)
        self.sprites = {}

    def sprite(self, sx, sy):
        k = (round(sx, 1), round(sy, 1))
        if k not in self.sprites:
            rx, ry = int(math.ceil(3 * k[0])) + 1, int(math.ceil(3 * k[1])) + 1
            yy, xx = np.mgrid[-ry:ry + 1, -rx:rx + 1].astype(np.float32)
            self.sprites[k] = np.exp(-(xx ** 2) / (2 * k[0] ** 2) - (yy ** 2) / (2 * k[1] ** 2))
        return self.sprites[k]

    def splat(self, img, x, y, spr, rgb):
        h, w = spr.shape
        x0, y0 = int(round(x)) - w // 2, int(round(y)) - h // 2
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(self.W, x0 + w), min(self.H, y0 + h)
        if xa >= xb or ya >= yb:
            return
        img[ya:yb, xa:xb] += spr[ya - y0:yb - y0, xa - x0:xb - x0, None] * rgb

    def centre_dim(self, x, y):
        # the type sits in the centre: embers there are dimmer, as if far behind it
        dx, dy = abs(x / self.W - 0.5) / 0.26, abs(y / self.H - 0.5) / 0.17
        return 1.0 - 0.6 * math.exp(-(dx ** 4 + dy ** 4))

    def frame(self, t):
        W, H, s = self.W, self.H, self.s
        img = np.zeros((H, W, 3), np.float32)
        img += np.array([0.010, 0.0065, 0.005], np.float32)
        # smoke
        a = np.roll(self.sm[0], int(t * 1.1) % 40, 0)[:20, :32] * (1 - (t * 1.1) % 1) + np.roll(self.sm[0], int(t * 1.1) % 40 + 1, 0)[:20, :32] * ((t * 1.1) % 1)
        b = np.roll(self.sm[1], int(t * 0.6) % 40, 0)[:20, :32] * (1 - (t * 0.6) % 1) + np.roll(self.sm[1], int(t * 0.6) % 40 + 1, 0)[:20, :32] * ((t * 0.6) % 1)
        q = (t * 2.2) % 80
        c = np.roll(self.sm[2], int(q), 0)[:40, :64]
        smoke = (self.up(0.6 * a + 0.4 * b) ** 2.0 * 0.7 + self.up2(c) ** 3.0 * 0.6) * self.smoke_mask
        img += smoke[..., None] * np.array([0.16, 0.075, 0.03], np.float32)
        # the glow of a fire below the frame: warm at the bottom edge, gone by 45 % height, flickering along its width
        g = self.glow[int(t * 3) % 8] * (1 - (t * 3) % 1) + self.glow[(int(t * 3) + 1) % 8] * ((t * 3) % 1)
        gx = np.interp(np.linspace(0, 63, W), np.arange(64), g).astype(np.float32)[None, :]
        gy = np.clip(1 - np.linspace(1, 0, H, dtype=np.float32)[:, None] / 0.45, 0, 1) ** 2.2
        img += (gy * (0.55 + 0.45 * gx))[..., None] * np.array([0.20, 0.07, 0.015], np.float32)
        # embers, with a short motion streak (shutter 1/48 s)
        e = self.e
        span = H + 240 * s
        for i in range(len(e['x'])):
            y = (e['y'][i] - e['v'][i] * t) % span - 120 * s
            x = (e['x'][i] + e['drift'][i] * t + e['amp'][i] * math.sin(6.283 * e['f'][i] * t + e['ph'][i])) % W
            life = min(1.0, max(0.0, (y + 40 * s) / (H * 0.95))) ** 0.8   # they die out as they rise
            fl = 0.75 + 0.25 * math.sin(6.283 * e['fl'][i] * t + e['ph'][i] * 3)
            br = e['b'][i] * life * fl * self.centre_dim(x, y)
            if br < 0.02:
                continue
            sig = e['sig'][i]
            spr = self.sprite(sig, sig + e['v'][i] / self.fps * 0.25)
            h = e['hot'][i]
            rgb = np.array([1.0, 0.36 + 0.42 * h, 0.06 + 0.30 * h ** 2], np.float32) * br * 1.6
            self.splat(img, x, y, spr, rgb)
            if br > 0.3:   # a soft halo: embers glow, they are not dots
                self.splat(img, x, y, self.sprite(sig * 4.5, sig * 4.5 + e['v'][i] / self.fps * 0.25), rgb * 0.07)
            if sig > 1.6 * s and br > 0.45:   # a hot white core in the largest, brightest ones
                self.splat(img, x, y, self.sprite(sig * 0.45, sig * 0.5), np.array([1.0, 0.92, 0.75], np.float32) * br * 0.9)
        bk = self.bokeh
        for i in range(len(bk['x'])):
            y = (bk['y'][i] - bk['v'][i] * t) % (H + 400 * s) - 200 * s
            x = bk['x'][i] + 30 * s * math.sin(0.4 * t + bk['ph'][i])
            self.splat(img, x, y, self.sprite(bk['sig'][i], bk['sig'][i]), np.array([1.0, 0.5, 0.15], np.float32) * bk['b'][i])
        # gold dust: vectorised glints
        d = self.d
        xs = ((d['x'] + d['sx'] * t) % W).astype(int)
        ys = ((d['y'] - d['v'] * t) % H).astype(int)
        gl = d['b'] * (0.08 + 0.92 * np.maximum(0, np.sin(6.283 * d['f'] * t + d['ph'])) ** 12)
        gold = np.array([1.0, 0.80, 0.42], np.float32)
        for dy, dx, w in ((0, 0, 1.0), (0, 1, 0.35), (0, -1, 0.35), (1, 0, 0.35), (-1, 0, 0.35)):
            yy, xx = np.clip(ys + dy, 0, H - 1), np.clip(xs + dx, 0, W - 1)
            np.add.at(img, (yy, xx), (gl[:, None] * w * 0.9) * gold)
        # one slow horizontal amber flare across the centre, behind the type (4.5 s to 9.5 s)
        if 4.5 <= t <= 9.5:
            u = (t - 4.5) / 5.0
            env = math.sin(math.pi * u) ** 1.5
            cx = (-0.25 + 1.5 * u) * W
            xx = np.arange(W, dtype=np.float32)[None, :]
            yy = np.arange(H, dtype=np.float32)[:, None]
            core = np.exp(-((xx - cx) / (0.45 * W)) ** 2) * np.exp(-((yy - 0.5 * H) / (2.2 * s)) ** 2)
            glow = np.exp(-((xx - cx) / (0.30 * W)) ** 2) * np.exp(-((yy - 0.5 * H) / (55 * s)) ** 2)
            spot = np.exp(-(((xx - cx) / (60 * s)) ** 2 + ((yy - 0.5 * H) / (60 * s)) ** 2))
            img += (core * 0.55 + glow * 0.10 + spot * 0.25)[..., None] * np.array([1.0, 0.55, 0.16], np.float32) * env
        img *= self.vig
        img = 1.0 - np.exp(-img * 1.35)   # soft shoulder, no hard clipping
        return img

    def to8(self, img, rng):
        img = np.clip(img + rng.normal(0, 0.006, img.shape[:2])[..., None].astype(np.float32), 0, 1) ** (1 / 1.15)
        return (img * 255 + rng.random(img.shape, dtype=np.float32)).clip(0, 255).astype(np.uint8)   # dithered: no banding


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default=None)
    ap.add_argument('--still', default=None, help='write one PNG frame instead (needs --at)')
    ap.add_argument('--at', type=float, default=6.0)
    ap.add_argument('--w', type=int, default=1920)
    ap.add_argument('--h', type=int, default=1080)
    ap.add_argument('--fps', type=int, default=24)
    ap.add_argument('--sec', type=float, default=14.0)
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--crf', type=int, default=26, help='x264 quality; 26 = about 2 MB for 14 s (v1.1; 18 made 36 MB for no visible gain)')
    a = ap.parse_args()
    p = Plate(a.w, a.h, a.fps, a.sec, a.seed)
    grain = np.random.default_rng(a.seed + 1)
    if a.still:
        f = p.to8(p.frame(a.at), grain)
        cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (a.w, a.h), '-i', '-', str(a.still)]
        subprocess.run(cmd, input=f.tobytes(), check=True)
        print('wrote', a.still)
        return 0
    if not a.out:
        sys.exit('give --out or --still')
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    n = int(round(a.sec * a.fps))
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (a.w, a.h), '-r', str(a.fps), '-i', '-',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', str(a.crf), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', str(a.out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        proc.stdin.write(p.to8(p.frame(k / a.fps), grain).tobytes())
        if k % 48 == 0:
            print('frame %d/%d' % (k, n), flush=True)
    proc.stdin.close()
    if proc.wait() != 0:
        sys.exit('ffmpeg failed')
    print('wrote %s (%d frames)' % (a.out, n))
    return 0


if __name__ == '__main__':
    sys.exit(main())
