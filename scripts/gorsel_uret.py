#!/usr/bin/env python3
"""Eksik görselleri Antigravity (agy) ile sırayla üretir.

Kullanım: python3 scripts/gorsel_uret.py <jobs.json>
jobs.json: [{"name": ..., "kind": "backgrounds"|"portraits", "prompt": ...}]
Görseller WebP (q90) olarak kaydedilir. Var olan dosyayı atlar; her görseli ayrı commit'ler. Kota dolunca 30 dk bekler;
--kota-bitince-dur verilirse beklemeden çıkar.
"""
import glob, json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAIN = os.path.expanduser("~/.gemini/antigravity-cli/brain")
SIZE = {"backgrounds": (1376, 774), "portraits": (1024, 1024), "logo": (1024, 1024)}
WAIT = 30 * 60
MAX_HOURS = 14


def log(*a):
    print(time.strftime("%H:%M"), *a, flush=True)


def generate(job):
    tag = f"tlof_{job['name']}"
    t0 = time.time()
    msg = (f"Generate exactly ONE image with your image generation tool, named {tag}, "
           f"using this prompt verbatim: {job['prompt']}  Do not edit any files. "
           "Reply only DONE when the image is generated, or QUOTA if image generation quota is exhausted.")
    try:
        out = subprocess.run(["agy", "-p", msg, "--mode", "accept-edits", "--print-timeout", "280s"],
                             capture_output=True, text=True, timeout=330, cwd=ROOT).stdout
    except subprocess.TimeoutExpired:
        out = "TIMEOUT"
    files = [f for f in glob.glob(f"{BRAIN}/*/{tag}_*.*") if os.path.getmtime(f) >= t0 - 5]
    return (max(files, key=os.path.getmtime) if files else None), out.strip()[-200:]


def main():
    jobs = json.load(open(sys.argv[1]))
    stop_on_quota = "--kota-bitince-dur" in sys.argv
    start, fails = time.time(), 0
    for job in jobs:
        ext = "png" if job["kind"] == "logo" else "webp"
        dest = f"{ROOT}/assets/images/{job['kind']}/{job['name']}.{ext}"
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        while not os.path.exists(dest):
            if time.time() - start > MAX_HOURS * 3600:
                log("süre doldu, çıkılıyor"); return
            src, out = generate(job)
            if not src:
                fails += 1
                log(f"başarısız ({fails}): {job['name']} :: {out}")
                if stop_on_quota and ("QUOTA" in out.upper() or fails >= 3):
                    log("kota doldu ya da üst üste hata, duruyor"); return
                if fails >= 2 and not stop_on_quota:
                    log("kota dolu sayılıyor, 30 dk bekleniyor"); time.sleep(WAIT); fails = 0
                continue
            fails = 0
            w, h = SIZE[job["kind"]]
            png = dest.rsplit(".", 1)[0] + ".tmp.png"
            subprocess.run(["sips", "-s", "format", "png", "-z", str(h), str(w), src, "--out", png],
                           capture_output=True, check=True)
            if ext == "webp":
                subprocess.run(["cwebp", "-quiet", "-q", "90", "-m", "6", png, "-o", dest], check=True)
                os.remove(png)
            else:
                os.replace(png, dest)
            subprocess.run(["git", "add", dest], cwd=ROOT, check=True)
            subprocess.run(["git", "commit", "-q", "-m", f"Görsel: {job['name']} ({job['kind']})", "--", dest],
                           cwd=ROOT, check=True)
            log(f"tamam: {job['name']}")
    log("HEPSİ BİTTİ")


if __name__ == "__main__":
    main()
