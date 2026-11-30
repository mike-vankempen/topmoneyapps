#!/usr/bin/env python3
"""Make a 10-second vertical TikTok "screen recording" of one Key Takeaway.

Usage:
  python3 _automation/make_tiktok.py <slug> "<text that appears in the takeaway>" "<hook caption>" <out.mp4> [seed]

- <slug>: page file name without .html (must be live on topmoneyapps.com)
- the text picks which Key Takeaways <li> to zoom in on and highlight (e.g. "$765")
- the hook is drawn at the top; "Follow for daily money facts" is drawn near the bottom
- seed (int) varies the background beat (tempo, chords, drum pattern); use a new seed per video
Requires: node + playwright (preinstalled), ffmpeg, Pillow, numpy.
"""
import json, math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR, S = 1080, 1920, 30, 10, 3
CTA = "Follow for daily money facts"
HOOK_FONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat-Italic[wght].ttf"
CTA_FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"

SHOT_JS = r"""
const { chromium } = require('playwright');
(async()=>{
 const [url,txt,out]=process.argv.slice(2);
 const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:480,height:1500},deviceScaleFactor:3});
 await p.goto(url,{waitUntil:'networkidle'});
 await p.addStyleTag({content:'*{animation:none!important;transition:none!important}'});
 let el=p.locator('li',{hasText:txt}).first();
 if(!(await el.count())) { console.error('TEXT NOT FOUND'); process.exit(2); }
 await el.scrollIntoViewIfNeeded();
 let bb=await el.boundingBox();
 const sy=await p.evaluate(()=>scrollY);
 await p.evaluate(y=>scrollTo(0,y), Math.max(0,sy+bb.y-750));
 await p.waitForTimeout(400);
 bb=await el.boundingBox();
 await p.screenshot({path:out});
 console.log(JSON.stringify([bb.x,bb.y,bb.x+bb.width,bb.y+bb.height]));
 await b.close();
})();
"""


def screenshot(slug, txt, png):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(SHOT_JS)
    r = subprocess.run(["node", f.name, f"https://topmoneyapps.com/{slug}.html", txt, png],
                       capture_output=True, text=True)
    os.unlink(f.name)
    if r.returncode:
        sys.exit(f"screenshot failed: {r.stderr.strip()}")
    return json.loads(r.stdout.strip().splitlines()[-1])


def beat(path, seed):
    rng = np.random.default_rng(seed)
    sr = 44100; n = int(sr * DUR); t = np.arange(n) / sr; out = np.zeros(n)
    bpm = [82, 85, 88, 90, 94][seed % 5]; b = 60 / bpm

    def add(sig, start, g=1.0):
        i = int(start * sr); j = min(n, i + len(sig))
        if i < n: out[i:j] += g * sig[:j - i]
    kt = np.arange(int(.35 * sr)) / sr; kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 9)
    st = np.arange(int(.2 * sr)) / sr; snare = np.convolve(rng.normal(0, 1, len(st)) * np.exp(-st * 22), np.ones(6) / 6, "same")
    ht = np.arange(int(.05 * sr)) / sr; hat = np.diff(rng.normal(0, 1, len(ht) + 1)) * np.exp(-ht * 80)
    swing = [0, 0.03, 0.05][seed % 3]
    for k in range(int(DUR / b) + 1):
        s = k * b
        if k % 4 == 0: add(kick, s, .9)
        if k % 4 == 2: add(kick, s + b * (0.5 if seed % 2 else 0), .6)
        if k % 2 == 1: add(snare, s + .01, .25)
        add(hat, s + b / 2 + swing, .12); add(hat, s, .07)
    f = lambda m: 440 * 2 ** ((m - 69) / 12)
    progs = [
        [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]],
        [[50, 53, 57, 60], [55, 59, 62, 65], [48, 52, 55, 59], [57, 60, 64, 67]],
        [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]],
        [[52, 55, 59, 62], [57, 60, 64, 67], [50, 53, 57, 60], [55, 58, 62, 65]],
    ]
    shift = [0, 2, -2, 3, -3][(seed // 5) % 5]
    chords = [[m + shift for m in c] for c in progs[seed % len(progs)]]
    bar = b * 4
    for c in range(int(DUR / bar) + 1):
        ch = chords[c % 4]; s = c * bar; L = int(bar * sr); tt = np.arange(L) / sr
        env = np.minimum(1, tt / .08) * np.exp(-tt * .6)
        sig = sum(np.sin(2 * np.pi * f(m) * tt * (1 + .002 * np.sin(np.pi * tt))) + .3 * np.sin(4 * np.pi * f(m) * tt) for m in ch) / 4
        add(sig * env, s, .35)
        add(np.sin(2 * np.pi * f(ch[0] - 12) * tt) * np.exp(-tt * 1.2), s, .35)
    cr = np.zeros(n); idx = rng.integers(0, n, 350); cr[idx] = rng.normal(0, .5, 350)
    out += np.convolve(cr, np.exp(-np.arange(60) / 8), "same") * .15 + rng.normal(0, .004, n)
    k = np.exp(-np.arange(12) / 4); out = np.convolve(out, k / k.sum(), "same")
    out *= np.minimum(1, t / .3) * np.minimum(1, (DUR - t) / .8)
    ct = np.arange(int(.03 * sr)) / sr
    click = np.sin(2 * np.pi * 2400 * ct) * np.exp(-ct * 400) + rng.normal(0, .3, len(ct)) * np.exp(-ct * 500)
    add(click, 2.5, .5); add(click, 2.58, .35); add(click, 6.0, .5)
    out = out / np.max(np.abs(out)) * .8
    stereo = np.stack([out, np.roll(out, 90)], 1)
    w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((stereo * 32767).astype("<i2").tobytes()); w.close()


def overlay(hook):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    font = ImageFont.truetype(HOOK_FONT, 70)
    try: font.set_variation_by_name("ExtraBold Italic")
    except Exception: pass
    lines, cur = [], ""
    for w_ in hook.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) > W - 140: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    y = 330; bh = 86 * len(lines)
    for yy in range(250, 330 + bh + 80):
        a = int(150 * min(1, (yy - 250) / 40, (330 + bh + 80 - yy) / 40))
        d.line((0, yy, W, yy), fill=(0, 0, 0, a))
    for ln in lines:
        tw = d.textlength(ln, font=font)
        d.text(((W - tw) / 2, y), ln, font=font, fill="white", stroke_width=7, stroke_fill="black"); y += 86
    f2 = ImageFont.truetype(CTA_FONT, 46); tw = d.textlength(CTA, font=f2); bx = (W - tw) / 2; by = 1390
    d.rounded_rectangle((bx - 30, by - 14, bx + tw + 30, by + 70), radius=22, fill=(0, 0, 0, 215))
    d.text((bx, by), CTA, font=f2, fill="white")
    return img


def cursor():
    c = Image.new("RGBA", (60, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.polygon([(4, 4), (4, 64), (18, 51), (28, 74), (38, 70), (28, 47), (46, 47)], fill="black")
    d.polygon([(9, 15), (9, 52), (19, 43), (29, 64), (32, 63), (22, 42), (36, 42)], fill="white")
    return c


def main():
    slug, txt, hook, out = sys.argv[1:5]
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else abs(hash(slug)) % 1000
    tmp = tempfile.mkdtemp()
    png = os.path.join(tmp, "page.png"); wav = os.path.join(tmp, "beat.wav")
    BOX = screenshot(slug, txt, png)
    beat(wav, seed)
    src = Image.open(png).convert("RGB")
    tx = 240 * S; ty = (BOX[1] + BOX[3]) / 2 * S
    cap = overlay(hook); cur = cursor()
    nl = max(1, round((BOX[3] - BOX[1]) / 24))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "25", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    N = FPS * DUR
    for i in range(N):
        t = i / (N - 1); e = t * t * (3 - 2 * t)
        z = 1.0 + .22 * e; cw = src.width / z; ch = cw * H / W
        jx = 6 * S * math.sin(i / 23) + 3 * S * math.sin(i / 7.3); jy = 5 * S * math.sin(i / 19 + 1) + 3 * S * math.cos(i / 9.1)
        cx = tx + jx; cy = ty + jy + (1 - e) * 40 * S - .10 * ch
        x0 = min(max(0, cx - cw / 2), src.width - cw); y0 = min(max(0, cy - ch / 2), src.height - ch)
        fr = src.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
        k = W / cw
        sel = min(1, max(0, (t - .25) / .35))
        if sel > 0:
            hl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
            X0, Y0, X1, Y1 = [(v * S - o) * k for v, o in zip(BOX, (x0, y0, x0, y0))]
            lh = (Y1 - Y0) / nl
            for j in range(nl):
                f = min(1, max(0, sel * nl - j))
                if f > 0: hd.rectangle((X0, Y0 + j * lh, X0 + (X1 - X0) * f, Y0 + (j + 1) * lh), fill=(56, 120, 255, 95))
            fr.alpha_composite(hl)
        dn = sel * nl; j = min(nl - 1, int(dn)); f = dn - j if dn < nl else 1
        mx = ((BOX[0] + (BOX[2] - BOX[0]) * f) * S - x0) * k + 4 * math.sin(i / 31)
        my = ((BOX[1] + (BOX[3] - BOX[1]) * (j + .5) / nl) * S - y0) * k - 10 + 4 * math.sin(i / 17)
        fr.alpha_composite(cur, (int(min(W - 80, mx)), int(my)))
        fr.alpha_composite(cap)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
