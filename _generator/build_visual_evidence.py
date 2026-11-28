"""Visual evidence from EXISTING artifacts only (final MP4, already-rendered raw frames, contact sheets, diagnostics).
No Blender, no GPU. Video frame index n (0-based) == engine frame n+1 (assembly writes f_0001..f_0642 in order).
Usage: python build_visual_evidence.py <scratch_dir>"""
import hashlib, json, subprocess, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[3]; PKG = Path(__file__).resolve().parents[1]
TMP = Path(sys.argv[1]); TMP.mkdir(parents=True, exist_ok=True)
P = ROOT / "projects/pilot_spare_cup"; VIDEO = P / "output/pilot_spare_cup.mp4"
BUILD = json.loads((P / "build/manifest.json").read_text())["build_id"]
plan = json.loads((P / "build/plan.json").read_text()); FPS = plan["fps"]
SHOTS = [(i + 1, s["f0"], s["f1"], s.get("kamera") or s.get("jenis") or "") for i, s in enumerate(plan["shots"])]
FONT = ImageFont.truetype(str(ROOT / "assets/fonts/Poppins-Bold.ttf"), 15)
OUT = PKG / "08_VISUAL_EVIDENCE"; IDX = []
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
VSHA = sha(VIDEO)
def shot_of(f): return next(f"shot_{n:03d}" for n, a, b, _ in SHOTS if a <= f <= b)
def tc(f): s = (f - 1) / FPS; return f"{int(s // 60):02d}:{s % 60:05.2f}"
def label(f): return f"f{f:04d}  {tc(f)}  {shot_of(f)}  {BUILD}"
def save_jpg(im, path, q=85, kind="", src="", note=""):
    path.parent.mkdir(parents=True, exist_ok=True)
    while True:
        im.convert("RGB").save(path, "JPEG", quality=q, optimize=True)
        if path.stat().st_size < 800_000 or q <= 50: break
        q -= 5
    IDX.append({"file": str(path.relative_to(PKG)), "kind": kind, "source": src, "note": note, "jpeg_quality": q,
                "bytes": path.stat().st_size, "sha256": sha(path), "size": list(im.size)})
def extract(frames, scale=None, tag="x"):
    """frames: engine frame numbers -> {frame: PIL image} via one ffmpeg pass (select by 0-based index)"""
    d = TMP / f"ex_{tag}"; shutil.rmtree(d, ignore_errors=True); d.mkdir()
    sel = "+".join(f"eq(n\\,{f - 1})" for f in frames)
    vf = f"select='{sel}'" + (f",scale={scale}" if scale else "")
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(VIDEO), "-vf", vf, "-vsync", "0", str(d / "%04d.png")], check=True)
    got = sorted(d.glob("*.png")); assert len(got) == len(frames), (len(got), len(frames))
    return {f: Image.open(g).copy() for f, g in zip(sorted(frames), got)}

# A) sequential contact sheets, every 5th frame
frames = list(range(1, int(plan["end"]) + 1, 5)); thumbs = extract(frames, "270:480", "seq")
COLS, ROWS, TW, TH = 8, 2, 270, 480
for k in range(0, len(frames), COLS * ROWS):
    chunk = frames[k:k + COLS * ROWS]
    sheet = Image.new("RGB", (COLS * TW, ROWS * (TH + 44)), (20, 20, 24)); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(chunk):
        x, y = (i % COLS) * TW, (i // COLS) * (TH + 44)
        sheet.paste(thumbs[f], (x, y + 44))
        d.text((x + 4, y + 2), f"f{f:04d}  {tc(f)}", font=FONT, fill=(255, 212, 0))
        d.text((x + 4, y + 22), f"{shot_of(f)}  {BUILD}", font=FONT, fill=(200, 200, 200))
    save_jpg(sheet, OUT / f"sequential_contact_sheets/seq_{k // (COLS*ROWS) + 1:02d}_f{chunk[0]:04d}-f{chunk[-1]:04d}.jpg",
             kind="sequential_contact_sheet", src=f"final MP4 sha256 {VSHA[:16]}",
             note=f"every 5th frame; labels: frame, timecode, shot, build; frames {chunk[0]}-{chunk[-1]}")
seq_index = [{"frame": f, "timecode": tc(f), "shot": shot_of(f), "build_id": BUILD} for f in frames]
(OUT / "sequential_contact_sheets/frames_index.json").write_text(json.dumps(seq_index, indent=0))

# B) per-shot first / mid / last frames at full resolution (graded, with subtitles, from the MP4)
pick = {n: (a, (a + b) // 2, b) for n, a, b, _ in SHOTS}
full = extract(sorted({f for v in pick.values() for f in v}), None, "full")
for n, fs in pick.items():
    for role, f in zip(("first", "mid", "last"), fs):
        im = full[f].copy(); ImageDraw.Draw(im).text((12, 10), label(f), font=FONT, fill=(255, 212, 0))
        save_jpg(im, OUT / f"per_shot_frames/shot_{n:03d}_{role}_f{f:04d}.jpg", kind="per_shot_frame",
                 src="final MP4 (graded + subtitles)", note=f"{role} frame of shot {n} ({SHOTS[n-1][3]})")

# C) raw (rendered PNG) vs graded (MP4) for each shot's mid frame
for n, fs in pick.items():
    f = fs[1]; raw = Image.open(P / f"build/frames_penuh/f_{f:04d}.png").convert("RGB").resize((540, 960))
    gr = full[f].resize((540, 960)); c = Image.new("RGB", (1090, 1000), (20, 20, 24)); d = ImageDraw.Draw(c)
    c.paste(raw, (0, 40)); c.paste(gr, (550, 40))
    d.text((6, 8), f"RAW render  {label(f)}", font=FONT, fill=(255, 255, 255)); d.text((556, 8), "GRADED (final MP4)", font=FONT, fill=(255, 212, 0))
    save_jpg(c, OUT / f"raw_vs_graded/shot_{n:03d}_f{f:04d}.jpg", kind="raw_vs_graded",
             src=f"build/frames_penuh/f_{f:04d}.png + final MP4", note="grade per shot: build/grade_auto.json")

# D) interaction moments (from build/interaksi.json phases)
groups = {"pick_cup_f156-f180": [156, 162, 168, 174, 180], "handover_f376-f396": [376, 382, 386, 390, 396],
          "drink_f485-f523": [485, 495, 505, 515, 523], "accepted_collision_f168-f172": [168, 169, 170, 171, 172]}
allf = extract(sorted({f for v in groups.values() for f in v}), "432:768", "inter")
for name, fs in groups.items():
    c = Image.new("RGB", (432 * len(fs), 768 + 26), (20, 20, 24)); d = ImageDraw.Draw(c)
    for i, f in enumerate(fs):
        c.paste(allf[f], (i * 432, 26)); d.text((i * 432 + 4, 4), label(f)[:40], font=FONT, fill=(255, 212, 0))
    save_jpg(c, OUT / f"interactions/{name}.jpg", kind="interaction_sequence", src="final MP4",
             note="phases from build/interaksi.json 'fase'; handover f390 is recorded there as 'tidak_terjangkau' (unreachable, residual 13.1 px)")

# D2) handover close-up (crop of the MP4 at full resolution): visible floating cup at f396 not flagged by final QC
hc = extract([390, 396, 402], "1080:1920", "ho")
c = Image.new("RGB", (3 * 550, 500 + 26), (20, 20, 24)); d = ImageDraw.Draw(c)
for i, f in enumerate((390, 396, 402)):
    c.paste(hc[f].crop((440, 900, 980, 1400)), (i * 550, 26)); d.text((i * 550 + 4, 4), label(f)[:40], font=FONT, fill=(255, 212, 0))
save_jpg(c, OUT / "interactions/handover_closeup_f390_f396_f402.jpg", kind="interaction_closeup", src="final MP4, crop x440-980 y900-1400",
         note="f390 cup still in Sam's other hand at hip while the reaching hand is empty; f396 cup floats unheld near the floor; "
              "f402 hidden behind Priya. interaksi.json: handover f390 'tidak_terjangkau'. Final qc.grip did not flag it (QC false negative).")

# E) existing artifacts copied as JPEG (originals untouched)
copies = [(P / "output/pilot_spare_cup_cek.png", "contact_sheets_current/pilot_contact_sheet_P4-48fc762d87.jpg", "contact sheet of last preview build (P4-48fc762d87; same scene content as final)"),
          (ROOT / "projects/brief_the_umbrella/output/brief_the_umbrella_cek.png", "contact_sheets_current/brief_contact_sheet_P4-b398d0ee63.jpg", "second brief, preview only"),
          (ROOT / "projects/brief_the_umbrella/output/camera_compare_shot002.png", "camera_comparison/brief_shot002_candidates.jpg", "camera.compare: 3 candidates, [2] applied"),
          (P / "build/still_raw/f_0170.png", "repairs/accepted_collision_still_f0170_raw.jpg", "QC still rendered during repair (cup/island overlap hidden)")]
for f in sorted((P / "build/cek").glob("graded_*.png")):
    copies.append((f, f"environments/pilot_modern_apartment_{f.stem}.jpg", "pilot preview still (graded), build P4-48fc762d87"))
for f in sorted((ROOT / "projects/brief_the_umbrella/build/cek").glob("graded_*.png")):
    copies.append((f, f"environments/brief_city_street_night_rain_{f.stem}.jpg", "brief preview still (graded), build P4-b398d0ee63"))
for name in ("base", "norim", "noshadow", "hisamp", "compare"):
    copies.append((TMP.parent / f"rimdiag/{name}.png", f"repairs/rim_light_diagnosis_{name}.jpg", "A/B diagnostic still, shot 2 f188, build P4-cb78050260 (scratch render during diagnosis)"))
for name, note in (("arms_raw", "raw arm sprite layers (no blotches in the source art)"), ("after", "after rim fix (left) + Maya bob after fix (right)")):
    copies.append((TMP.parent / f"{name}.png", f"repairs/{name}.jpg", note))
for src, dst, note in copies:
    if Path(src).exists():
        save_jpg(Image.open(src), OUT / dst, kind="existing_artifact_copy", src=str(Path(src)).replace(str(Path.home()), "~"), note=note)
    else:
        IDX.append({"file": dst, "kind": "MISSING", "source": str(src), "note": note})
(OUT / "index.json").write_text(json.dumps({"video_sha256": VSHA, "build_id": BUILD, "files": IDX}, indent=1))
print(len(IDX), "files; max bytes", max(i.get("bytes", 0) for i in IDX))
