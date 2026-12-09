#!/usr/bin/env python3
"""Render video 'Skill Breakdown' gaya kartun 3D (9:16) dari spec JSON.
Pakai: python render.py spec.json   (butuh ffmpeg + Pillow)"""
import json, math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
LIME = (190, 255, 40, 255); DARK = (20, 22, 26, 230); WHITE = (255, 255, 255, 255)
FONTS = ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"]
def font(sz):
    for f in FONTS:
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")

def title_pill(d, text):                       # hook: pil putih, teks hitam
    f = font(64); w = d.textlength(text, font=f)
    x0, y0 = 160, 120; d.rounded_rectangle([x0, y0, x0 + w + 70, y0 + 110], 22, fill=WHITE)
    d.text((x0 + 35, y0 + 18), text, font=f, fill=(0, 0, 0, 255))

def badge(d, name, step, total):              # badge kiri atas + progress dash
    f1, f2 = font(46), font(24); w = max(d.textlength(name, font=f1), 260) + 60
    x0, y0 = 50, 90; d.rounded_rectangle([x0, y0, x0 + w, y0 + 120], 14, fill=DARK)
    d.rectangle([x0, y0 + 14, x0 + 8, y0 + 106], fill=LIME)
    d.text((x0 + 28, y0 + 12), name.upper(), font=f1, fill=WHITE)
    d.text((x0 + 28, y0 + 74), f"BREAKDOWN {step}/{total}", font=f2, fill=LIME)
    sx = x0 + 28 + d.textlength(f"BREAKDOWN {step}/{total}", font=f2) + 18
    for i in range(total):
        d.rounded_rectangle([sx + i*42, y0 + 84, sx + i*42 + 32, y0 + 94], 5,
                            fill=LIME if i < step else (120, 120, 120, 255))

def ring(d, x, y, r=90):                       # lingkaran putus-putus (fokus bola)
    for a in range(0, 360, 30):
        d.arc([x-r, y-r, x+r, y+r], a, a + 22, fill=WHITE, width=9)

def arrow(d, pts, curve=0.0):                  # panah hijau lime (lurus/melengkung)
    (x1, y1), (x2, y2) = pts
    mx, my = (x1+x2)/2 - (y2-y1)*curve, (y1+y2)/2 + (x2-x1)*curve
    path = [((1-t)**2*x1 + 2*(1-t)*t*mx + t*t*x2, (1-t)**2*y1 + 2*(1-t)*t*my + t*t*y2)
            for t in [i/30 for i in range(31)]]
    d.line(path, fill=LIME, width=10, joint="curve")
    ang = math.atan2(path[-1][1]-path[-2][1], path[-1][0]-path[-2][0])
    hx, hy = path[-1]; s = 38
    d.polygon([(hx + s*math.cos(ang), hy + s*math.sin(ang)),
               (hx + s*math.cos(ang+2.4), hy + s*math.sin(ang+2.4)),
               (hx + s*math.cos(ang-2.4), hy + s*math.sin(ang-2.4))], fill=LIME)

def foot(d, x, y):                             # elips lime di kaki pivot
    d.ellipse([x-110, y-40, x+110, y+40], outline=LIME, width=8)

def label(d, x, y, n, text):                   # label "2 PIVOT & TURN"
    f = font(40); w = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + w + 110, y + 72], 12, fill=DARK)
    d.rounded_rectangle([x + 14, y + 12, x + 62, y + 60], 8, fill=LIME)
    d.text((x + 26, y + 14), str(n), font=f, fill=(0, 0, 0, 255))
    d.text((x + 80, y + 14), text, font=f, fill=WHITE)

def overlay_png(seg, spec, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if seg.get("title"): title_pill(d, seg["title"])
    if seg.get("step"): badge(d, spec["skill_name"], seg["step"], spec["total_steps"])
    for o in seg.get("annotations", []):
        t = o["type"]
        if t == "ring": ring(d, *o["at"], o.get("r", 90))
        elif t == "arrow": arrow(d, [o["from"], o["to"]], o.get("curve", 0))
        elif t == "foot": foot(d, *o["at"])
        elif t == "label": label(d, *o["at"], o.get("n", seg.get("step", 1)), o["text"].upper())
    im.save(path)

def main(spec_path):
    spec = json.load(open(spec_path)); tmp = tempfile.mkdtemp(); parts = []
    for i, seg in enumerate(spec["segments"]):
        png, out = f"{tmp}/o{i}.png", f"{tmp}/s{i}.mp4"; overlay_png(seg, spec, png)
        speed = seg.get("speed", 1.0)
        vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"setpts=PTS/{speed},fps=30[v];[v][1:v]overlay=0:0[o]")
        if seg.get("freeze"): vf = vf.replace("fps=30[v]", f"fps=30,tpad=stop_mode=clone:stop_duration={seg['freeze']}[v]")
        cmd = [FFMPEG, "-y", "-v", "error", "-ss", str(seg.get("start", 0))]
        if "end" in seg: cmd += ["-to", str(seg["end"])]
        cmd += ["-i", seg["clip"], "-i", png, "-filter_complex", vf, "-map", "[o]", "-an",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", out]
        subprocess.run(cmd, check=True); parts.append(out)
    lst = f"{tmp}/l.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    cmd = [FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst]
    if spec.get("music"): cmd += ["-i", spec["music"], "-shortest", "-c:a", "aac"]
    cmd += ["-c:v", "copy", spec.get("output", "output.mp4")]
    subprocess.run(cmd, check=True); print("OK ->", spec.get("output", "output.mp4"))

if __name__ == "__main__": main(sys.argv[1])
