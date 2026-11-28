"""Before/after repair comparisons composed from images the agent viewed during the session (recovered from the
transcript into 08_VISUAL_EVIDENCE/viewed_during_session). No rendering. Output JPEG < 800 KB."""
import json, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
PKG = Path(__file__).resolve().parents[1]; V = PKG / "08_VISUAL_EVIDENCE/viewed_during_session"; OUT = PKG / "08_VISUAL_EVIDENCE/repairs"
FONT = ImageFont.truetype(str(PKG.parents[1] / "assets/fonts/Poppins-Bold.ttf"), 22)
def g(prefix): return next(V.glob(prefix + "*"))
PAIRS = [
 ("before_after_face_cut_shots6-7.jpg", "Repair: Priya's face cut by frame edge in MCU shots 6-7 (repair.camera distance x1.25)",
  [("BEFORE  P4-1551dfe22a (first preview)", "2026-11-28T0227_pilot"), ("AFTER  P4-7a4b73f066 (repair round 1)", "2026-11-28T0230_pilot")]),
 ("before_after_180_line_shot5.jpg", "Repair: 180-degree line shots 4->5 (attempt 2 OTS via camera.compose -> attempt 3 shoulder: left)",
  [("BEFORE  P4-c1465e29ac (after attempts 1-2)", "2026-11-28T0232_pilot"), ("AFTER  P4-cb78050260 (shoulder: left)", "2026-11-28T0254_pilot")]),
 ("before_after_rim_light_pilot.jpg", "Engine fix: rim light only on inked edges (sleeve blotches)",
  [("BEFORE  P4-cb78050260", "2026-11-28T0254_pilot"), ("AFTER  P4-48fc762d87", "2026-11-28T0310_pilot")]),
 ("before_after_brief_rain_bob.jpg", "Brief: rain fade near camera + bob side part (engine) + sky_light/rain_density + shot 2 camera (project)",
  [("BEFORE  P4-8a2b832adc", "2026-11-28T0254_brief"), ("MIDDLE  P4-40e2a1d454", "2026-11-28T0310_brief"), ("AFTER  P4-b398d0ee63", "2026-11-28T0316_brief")]),
]
idx = []
for name, title, rows in PAIRS:
    ims = [(lab, Image.open(g(p)).convert("RGB")) for lab, p in rows]
    W = max(i.width for _, i in ims); H = 44 + sum(i.height + 36 for _, i in ims)
    c = Image.new("RGB", (W, H), (24, 24, 28)); d = ImageDraw.Draw(c); d.text((8, 8), title, font=FONT, fill=(255, 210, 60)); y = 44
    for lab, im in ims:
        d.text((8, y + 4), lab, font=FONT, fill=(235, 235, 235)); c.paste(im, (0, y + 36)); y += im.height + 36
    q = 90
    while True:
        c.save(OUT / name, quality=q)
        if (OUT / name).stat().st_size < 800_000 or q < 50: break
        q -= 8
    idx.append({"file": f"repairs/{name}", "title": title, "sources": [str(g(p).name) for _, p in rows],
                "sha256": hashlib.sha256((OUT / name).read_bytes()).hexdigest(), "bytes": (OUT / name).stat().st_size,
                "note": "composed from images viewed during the session; build mapping by time, see 08 README"})
(OUT / "before_after_index.json").write_text(json.dumps(idx, indent=1)); print([(i["file"], i["bytes"]) for i in idx])
