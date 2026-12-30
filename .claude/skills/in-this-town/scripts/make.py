"""Build an episode:  python3 make.py <episode folder> [vo|render|edit|all] [--draft] [--only s1,s2]
Episode folder needs vo_lines.txt, episode.json and shots.py (copy ../example to start)."""
import hashlib, json, os, re, subprocess, sys, difflib, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import setup as S

if os.environ.get("ITT_CHILD") != "1":  # hop into the managed Python
    if not os.path.exists(S.py("env")):
        sys.exit("Run setup.py first.")
    sys.exit(subprocess.call([S.py("env"), os.path.abspath(__file__)] + sys.argv[1:], env=dict(os.environ, ITT_CHILD="1", PYTHONUTF8="1")))

import numpy as np, soundfile as sf, imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont
FF = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error"]
FPS, SR, RATE = 30, 48000, 24000
args = [a for a in sys.argv[1:] if not a.startswith("--")]
only = None
if "--only" in sys.argv:
    v = sys.argv[sys.argv.index("--only") + 1]; only = v.split(","); args.remove(v)
if not args:
    sys.exit(__doc__)
EP = os.path.abspath(args[0]); STEP = args[1] if len(args) > 1 else "all"
DRAFT = "--draft" in sys.argv
B = os.path.join(EP, "build"); os.makedirs(B, exist_ok=True)
p = lambda *a: os.path.join(B, *a)
CFG = json.load(open(os.path.join(EP, "episode.json"), encoding="utf-8"))
norm = lambda w: re.sub(r"[^\w]", "", w).lower()


def ff(*a):
    subprocess.run(FF + [str(x) for x in a], check=True)


def vo():
    from kokoro_onnx import Kokoro
    K = Kokoro(os.path.join(S.HOME, "kokoro-v1.0.onnx"), os.path.join(S.HOME, "voices-v1.0.bin"))
    out, words, t = [], [], 0.0
    for row in open(os.path.join(EP, "vo_lines.txt"), encoding="utf-8").read().strip().splitlines():
        q = row.split("|"); pause = float(q.pop(0)); robot = q[0] == "ROBOT"
        if robot: q.pop(0)
        text, spd = q[0].strip(), float(q[1]) if len(q) > 1 else 1.05
        a, _ = K.create(text, voice=CFG.get("voice", "am_fenrir"), speed=spd, lang="en-us")
        a = np.asarray(a).squeeze(); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(nz[0] - 600, 0):nz[-1] + 1200]
        ws = text.split(); n = np.cumsum([0] + [len(w) + 1 for w in ws]) / sum(len(w) + 1 for w in ws) * len(a) / RATE
        words += [{"w": w, "s": t + n[i], "e": t + n[i + 1]} for i, w in enumerate(ws)]  # estimate, refined below
        if robot:
            sf.write(p("r.wav"), a, RATE)
            ff("-i", p("r.wav"), "-af", "afftfilt=real='hypot(re,im)':imag='0':win_size=512:overlap=0.75,aecho=0.8:0.6:20:0.3,volume=1.4", "-ac", 1, "-ar", RATE, p("r2.wav"))
            a, _ = sf.read(p("r2.wav"))
        out += [a, np.zeros(int(pause * RATE))]; t += len(a) / RATE + pause
    sf.write(p("raw.wav"), np.concatenate(out).astype("float32"), RATE)
    ff("-i", p("raw.wav"), "-af", "highpass=f=80,acompressor=threshold=-20dB:ratio=1.6:attack=8:release=120:makeup=2,alimiter=limit=0.85,loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", SR, "-ac", 1, p("vo.wav"))
    try:  # exact word times; the estimate above stays for any word it mishears
        from faster_whisper import WhisperModel
        ff("-i", p("vo.wav"), "-ar", 16000, "-ac", 1, p("vo16.wav"))
        segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(sf.read(p("vo16.wav"), dtype="float32")[0], word_timestamps=True)
        H = [w for s in segs for w in s.words]
        sm = difflib.SequenceMatcher(None, [norm(w["w"]) for w in words], [norm(h.word) for h in H], autojunk=False)
        hit = 0
        for m in sm.get_matching_blocks():
            for k in range(m.size):
                words[m.a + k].update(s=float(H[m.b + k].start), e=float(H[m.b + k].end)); hit += 1
        print(f"word check: {hit}/{len(words)} heard exactly. Heard: " + " ".join(h.word.strip() for h in H))
    except Exception as e:
        print("word timing is estimated (speech check unavailable):", e)
    for i in range(1, len(words)):
        words[i]["s"] = max(words[i]["s"], words[i - 1]["s"] + 0.04)
    json.dump(words, open(p("words.json"), "w"), indent=0)
    print(f"voiceover {t:.1f}s -> {p('vo.wav')}")


def timing():
    """Every cut and cue is pinned to a word number, so it follows the voice."""
    if not os.path.exists(p("words.json")):
        sys.exit("Run the vo step first.")
    W = json.load(open(p("words.json"))); sh = CFG["shots"]
    for x in [s["word"] for s in sh] + [c["word"] for c in CFG.get("sfx", [])]:
        if not 0 <= x < len(W): sys.exit(f"episode.json uses word {x}, but the script only has words 0-{len(W) - 1}")
    f = [0] + [round((W[s["word"]]["s"] - 0.1) * FPS) for s in sh[1:]] + [round((W[-1]["e"] + CFG.get("hold", 0.6)) * FPS)]
    if any(b <= a for a, b in zip(f, f[1:])): sys.exit("episode.json: shots must be in word order and not share a word")
    return W, {s["id"]: {"start": a, "frames": b - a} for s, a, b in zip(sh, f, f[1:])}, f[-1]


def render():
    blender = S.find_blender() or sys.exit("Blender not found. Install it from https://www.blender.org/download/")
    W, T, _ = timing(); pct = 50 if DRAFT else 100
    src = "".join(open(x, encoding="utf-8").read() for x in (os.path.join(EP, "shots.py"), os.path.join(HERE, "lib.py")))
    if only and set(only) - set(T): sys.exit(f"Unknown shot: {set(only) - set(T)}")
    for sid, t in T.items():
        if only and sid not in only: continue
        job = dict(t, shot=sid, pct=pct, out=p("frames_" + sid), words=[round(w["s"] * FPS) - t["start"] + 1 for w in W])
        key = hashlib.md5((src + json.dumps(job)).encode()).hexdigest(); kf, mp4 = p(sid + ".key"), p(sid + ".mp4")
        if os.path.exists(mp4) and os.path.exists(kf) and open(kf).read() == key:
            print(sid, "unchanged"); continue
        shutil.rmtree(job["out"], ignore_errors=True); os.makedirs(job["out"])
        json.dump(job, open(p("job.json"), "w"))
        with open(p(sid + ".log"), "w") as log:
            r = subprocess.run([blender, "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.join(EP, "shots.py"), "--", p("job.json"), HERE], stdout=log, stderr=log)
        n = len(os.listdir(job["out"]))
        if r.returncode or n != t["frames"]:
            tail = open(p(sid + ".log"), errors="replace").read()[-1500:]
            sys.exit(f"{sid} FAILED ({n}/{t['frames']} frames). Blender said:\n{tail}")
        ff("-framerate", FPS, "-i", os.path.join(job["out"], "f_%04d.jpg"), "-vf", "scale=1080:1920:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", 16, "-pix_fmt", "yuv420p", mp4)
        open(kf, "w").write(key); shutil.rmtree(job["out"], ignore_errors=True)
        print(f"{sid} rendered, {n} frames", flush=True)


def synth(kind, dur):
    d = {"boom": 2.5, "glitch": 0.5}.get(kind, dur); t = np.arange(int(d * SR)) / SR; r = np.random.default_rng(1).uniform(-1, 1, len(t))
    if kind == "boom": return 0.6 * np.sin(2 * np.pi * (38 * t + 8 * (1 - np.exp(-6 * t)))) * np.exp(-2.2 * t)
    if kind == "glitch": return 0.09 * np.repeat(r[::24], 24)[:len(t)] * (t % 0.09 < 0.035)
    if kind == "drone": return (0.07 * np.sin(2 * np.pi * 55 * t) + 0.04 * np.sin(2 * np.pi * 82.4 * t)) * np.minimum(t / 0.4, 1)
    path = os.path.join(EP, kind)
    if not os.path.exists(path): sys.exit(f"Sound not found: {kind}. Use boom, glitch, drone or a file in the episode folder")
    return load(path)


def load(path):
    ff("-i", path, "-ac", 1, "-ar", SR, p("tmp.wav")); return sf.read(p("tmp.wav"))[0]


def edit():
    W, T, end = timing(); total = end + 15; L = int(total / FPS * SR); stop = int(end / FPS * SR)
    for s in T:
        if not os.path.exists(p(s + ".mp4")): sys.exit(f"Shot {s} is not rendered yet")
    mix = np.zeros(L); v = sf.read(p("vo.wav"))[0][:L]; mix[:len(v)] += v
    def put(a, at, g=1.0):
        i = int(at * SR); a = a[:max(L - i, 0)]; mix[i:i + len(a)] += a * g
    if CFG.get("music"):
        m = load(os.path.join(EP, CFG["music"])); cut = W[CFG["music_cut_word"]]["s"] if "music_cut_word" in CFG else end / FPS
        m = np.resize(m, int(cut * SR)); rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
        m[-960:] *= np.linspace(1, 0, 960); put(m, 0, rms(v) / rms(m) * 10 ** (-12 / 20))
    for c in CFG.get("sfx", []):
        at = max(W[c["word"]]["s"] + c.get("offset", 0), 0); put(synth(c["sound"], end / FPS - at), at, 10 ** (c.get("db", 0) / 20))
    mix[stop:] = 0; sf.write(p("mix.wav"), mix / max(1, np.abs(mix).max()), SR)
    font = os.path.join(HERE, "..", "fonts", "ArchivoBlack-Regular.ttf"); keys = {norm(k) for k in CFG.get("yellow", [])}
    shutil.rmtree(p("cap"), ignore_errors=True); os.makedirs(p("cap"))
    for f in range(total):  # captions are drawn here, so ffmpeg needs no subtitle support
        im = Image.new("RGBA", (1080, 260)); t = f / FPS
        i = max((k for k, w in enumerate(W) if w["s"] <= t), default=None)
        if i is not None and f < end and t < (W[i + 1]["s"] if i + 1 < len(W) and W[i + 1]["s"] - W[i]["e"] < 0.6 else W[i]["e"] + 0.25):
            a = t - W[i]["s"]; sc = 0.85 if a < 0.033 else 1.06 if a < 0.067 else 1.0
            word = W[i]["w"].strip(".,!?;:\"").upper(); size = 118
            while ImageFont.truetype(font, size).getlength(word) > 940: size -= 4
            ImageDraw.Draw(im).text((540, 130), word, font=ImageFont.truetype(font, int(size * sc)), anchor="mm", stroke_width=9, stroke_fill="black", fill="#FFE500" if norm(word) in keys else "white")
        im.save(p("cap", f"c_{f:05d}.png"), compress_level=1)
    with open(p("list.txt"), "w") as fh: fh.writelines(f"file '{s}.mp4'\n" for s in T)
    name = re.sub(r"[^\w \-]", "", CFG.get("title", "episode")) + ("_DRAFT" if DRAFT else "") + ".mp4"; dst = os.path.join(EP, name)
    ff("-f", "concat", "-i", p("list.txt"), "-framerate", FPS, "-i", p("cap", "c_%05d.png"), "-i", p("mix.wav"), "-filter_complex",
       "[0:v]tpad=stop=15:color=black[b];[b][1:v]overlay=0:1022,format=yuv420p[v];[2:a]loudnorm=I=-14:TP=-1:LRA=11[a]",
       "-map", "[v]", "-map", "[a]", "-r", FPS, "-c:v", "libx264", "-crf", 17, "-c:a", "aac", "-b:a", "256k", "-ar", SR, "-t", total / FPS, "-movflags", "+faststart", dst)
    n = min(total, 20); ff("-i", dst, "-vf", f"fps={n * FPS / total},scale=180:-1,tile=10x2", "-frames:v", 1, p("contact.jpg"))
    shutil.rmtree(p("cap")); print(f"DONE {total / FPS:.1f}s -> {dst}\nContact sheet: {p('contact.jpg')}")


steps = {"vo": [vo], "render": [render], "edit": [edit], "all": [vo, render, edit]}
for fn in steps.get(STEP) or sys.exit(__doc__):
    fn()
