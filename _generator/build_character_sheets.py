"""Character sheets for the style audit. GENERATED FOR THIS PACKAGE with the same PIL code path as the
`character.preview` tool (engine/chars.draw_human): CPU only, no Blender, no GPU (measured ~4.5 min for 128 drawings).
Covers the 12 style presets (most never used in a production) and the 4 production cast members."""
import json, sys, hashlib, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from engine import chars as C
from studio.core.compile import Compiler
from studio.registry import styles as S
import yaml
PKG = Path(__file__).resolve().parents[1]; OUT = PKG / "05_STYLES/character_sheets"
FONT = ImageFont.truetype(str(ROOT / "assets/fonts/Poppins-Bold.ttf"), 18)
presets = S.get("hybrid_cartoon").character_presets()
VARIANTS = [("front neutral", {"expr": "neutral"}), ("smile", {"expr": "smile"}), ("talk", {"expr": "talk"}),
            ("surprised", {"expr": "surprised"}), ("sad", {"expr": "sad"}), ("3/4 view", {"view": "q", "expr": "neutral"}),
            ("profile", {"view": "s", "expr": "neutral"}), ("back", {"view": "back"})]
def sheet(rows, path, title):
    tw, th = C.W // 4, C.H // 4
    img = Image.new("RGB", (tw * len(VARIANTS) + 260, (th + 10) * len(rows) + 50), (30, 30, 34)); d = ImageDraw.Draw(img)
    d.text((10, 12), title, font=FONT, fill=(255, 212, 0))
    for r, (name, spec, note) in enumerate(rows):
        y = 50 + r * (th + 10); d.text((8, y + 8), name, font=FONT, fill=(255, 255, 255))
        for k, line in enumerate(note.split("\n")[:6]): d.text((8, y + 36 + 22 * k), line[:28], font=ImageFont.truetype(str(ROOT / "assets/fonts/Poppins-Bold.ttf"), 13), fill=(170, 170, 170))
        sp = C.normalize(spec)
        for i, (lab, v) in enumerate(VARIANTS):
            im = C.draw_human(sp, v).im.resize((tw, th), Image.LANCZOS)
            bg = Image.new("RGBA", im.size, (96, 104, 122, 255)); bg.alpha_composite(im)
            img.paste(bg.convert("RGB"), (260 + i * tw, y))
            if r == 0: d.text((260 + i * tw + 4, 30), lab, font=ImageFont.truetype(str(ROOT / "assets/fonts/Poppins-Bold.ttf"), 14), fill=(200, 200, 200))
    q = 88
    while True:
        img.save(path, "JPEG", quality=q, optimize=True)
        if path.stat().st_size < 800_000 or q <= 50: break
        q -= 6
    return {"file": str(path.relative_to(PKG)), "bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "rows": [r[0] for r in rows]}
idx = []; t0 = time.time(); c = Compiler()
rows = []
for name, p in presets.items():
    o = c.cast({name: {"preset": name}}, presets)[name]
    look = p.get("look", {})
    note = "\n".join(f"{k}: {v if not isinstance(v, list) else '/'.join(map(str, v))}" for k, v in look.items() if k in ("skin", "hair", "top", "age", "beard", "hijab"))
    rows.append((name, o.get("rupa", {}), f"h {p.get('height', '-')}\n" + note))
for k in range(0, len(rows), 6):
    idx.append(sheet(rows[k:k + 6], OUT / f"presets_{k // 6 + 1}.jpg", f"hybrid_cartoon character presets ({k + 1}-{min(k + 6, len(rows))} of {len(rows)}) -- generated for this review (PIL, CPU)"))
cast = []
for proj in ("pilot_spare_cup", "brief_the_umbrella"):
    st = yaml.safe_load((ROOT / f"projects/{proj}/story.yaml").read_text().split("\n", 2)[2])
    for n, cd in st["tokoh"].items(): cast.append((f"{n} ({proj.split('_')[0]})", cd.get("rupa", {}), f"production cast\n{proj}"))
idx.append(sheet(cast, OUT / "production_cast.jpg", "Production cast (as compiled in story.yaml) -- generated for this review (PIL, CPU)"))
(OUT / "index.json").write_text(json.dumps({"generated_for_review": True, "method": "engine/chars.draw_human (PIL, CPU), same as character.preview",
                                            "seconds": round(time.time() - t0, 1), "chars_version": C.VERSION, "sheets": idx}, indent=1))
print(len(idx), "sheets in", round(time.time() - t0, 1), "s;", [i["bytes"] for i in idx])
