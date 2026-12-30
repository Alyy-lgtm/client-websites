"""One-time setup for In This Town. Run with ANY Python 3.8+:  python3 setup.py   (Windows: py setup.py)
Installs everything into ~/.in-this-town and touches nothing else. Safe to run again."""
import glob, os, shutil, subprocess, sys, urllib.request, venv

HOME = os.environ.get("ITT_HOME") or os.path.join(os.path.expanduser("~"), ".in-this-town")
WIN = os.name == "nt"
MODELS = {"kokoro-v1.0.onnx": 325532387, "voices-v1.0.bin": 28214398}
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
PKGS = ["kokoro-onnx==0.6.1", "soundfile", "faster-whisper", "pillow", "imageio-ffmpeg", "certifi"]


def py(env):
    return os.path.join(HOME, env, "Scripts" if WIN else "bin", "python.exe" if WIN else "python")


def find_blender():
    c = [os.environ.get("BLENDER"), shutil.which("blender"),
         "/Applications/Blender.app/Contents/MacOS/Blender",
         os.path.expanduser("~/Applications/Blender.app/Contents/MacOS/Blender"), "/snap/bin/blender"]
    for root in (os.environ.get("ProgramFiles"), os.environ.get("ProgramW6432")):
        if root:
            c += sorted(glob.glob(os.path.join(root, "Blender Foundation", "Blender*", "blender.exe")), reverse=True)
    return next((p for p in c if p and os.path.isfile(p)), None)


def fetch(name, size):
    dst = os.path.join(HOME, name)
    if os.path.exists(dst) and os.path.getsize(dst) == size:
        return
    print(f"Downloading {name} ({size // 1000000} MB)...", flush=True)
    import certifi, ssl
    ctx = ssl.create_default_context(cafile=certifi.where())
    urllib.request.install_opener(urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx)))
    urllib.request.urlretrieve(URL + name, dst + ".part")
    if os.path.getsize(dst + ".part") != size:
        sys.exit(f"{name} did not download completely. Check the internet connection and run setup again.")
    os.replace(dst + ".part", dst)


def main():
    if sys.version_info < (3, 8):
        sys.exit("Needs Python 3.8 or newer.")
    os.makedirs(HOME, exist_ok=True)
    if not os.path.exists(py("boot")):
        venv.create(os.path.join(HOME, "boot"), with_pip=True)
    subprocess.check_call([py("boot"), "-m", "pip", "install", "-q", "--disable-pip-version-check", "uv"])
    uv = [py("boot"), "-m", "uv"]
    if not os.path.exists(py("env")):  # uv brings its own Python 3.12, whatever the machine has
        subprocess.check_call(uv + ["venv", "-q", "--python", "3.12", os.path.join(HOME, "env")])
    print("Installing voice and video tools...", flush=True)
    subprocess.check_call(uv + ["pip", "install", "-q", "--python", py("env")] + PKGS)
    # run the download in the managed Python: python.org Python on Mac often has no certificates
    if subprocess.call([py("env"), os.path.abspath(__file__), "--models"]):
        sys.exit(f"Voice model download failed. Download {' and '.join(MODELS)} from\n{URL}\ninto {HOME}, then run setup again.")
    b = find_blender()
    if not b:
        sys.exit("Everything is installed except Blender. Get it free from https://www.blender.org/download/ "
                 "then run setup again (or set the BLENDER variable to its full path).")
    print("Blender:", b)
    print("READY")


if __name__ == "__main__":
    if "--models" in sys.argv:
        for n, size in MODELS.items():
            fetch(n, size)
    else:
        main()
