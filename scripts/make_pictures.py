#!/usr/bin/env python3
"""Make ad pictures through OpenRouter from a prompts file.

  python3 make_pictures.py prompts.md --only treadmill --models gpt,nano,seedream,muse   compare models on one picture
  python3 make_pictures.py prompts.md --only treadmill,helmet --models gpt --takes 2      two takes of two pictures
  python3 make_pictures.py prompts.md --dry-run                                      show what would be sent, spend nothing

Prompts file: a "## Style block" section, then one "## short-name" section per picture. In each, lines starting
with > are the prompt. Optional lines: "ratio: 4:5" (default 3:4), "refs: logo.png, old.png" (reference images,
paths relative to the prompts file, numbered in that order), "style: no" (leave the style block out, for edits).

Pictures and log.csv (what each one cost) go to pictures/ beside the prompts file.
Key: the OPENROUTER_API_KEY environment variable, or a macOS Keychain item of that name.
"""
import argparse, base64, csv, json, mimetypes, os, re, shutil, subprocess, sys, threading, time
import urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = os.environ.get("OPENROUTER_BASE", "https://openrouter.ai/api/v1")
# short name: (OpenRouter model id, settings, usual price per picture in dollars, highest price to allow for in the spending cap)
MODELS = {
    "gpt": ("openai/gpt-image-2.6-sunburst", {"quality": "high"}, 0.08, 0.40),
    "draft": ("openai/gpt-image-2.6-sunburst", {"quality": "low"}, 0.05, 0.10),  # the same model, rough: for checking the idea and the angle
    "nano": ("google/gemini-nano-banana-3", {"resolution": "2K"}, 0.06, 0.08),
    "nanopro": ("google/gemini-3-pro-image", {"resolution": "2K"}, 0.15, 0.20),
    "seedream": ("bytedance-seed/seedream-5-5", {"resolution": "2K"}, 0.04, 0.08),
    "muse": ("meta/muse-image-2", {"resolution": "2K"}, 0.01, 0.02),
}
# GPT Image takes an exact size (edges in multiples of 16); the others take a ratio.
SIZES = {"3:4": "1536x2048", "4:5": "1536x1920", "9:16": "1152x2048", "1:1": "1536x1536", "2:3": "1360x2048", "16:9": "2048x1152"}

def get_key():
    if os.environ.get("OPENROUTER_API_KEY"): return os.environ["OPENROUTER_API_KEY"].strip()
    if not shutil.which("security"): return ""
    r = subprocess.run(["security", "find-generic-password", "-s", "OPENROUTER_API_KEY", "-w"], capture_output=True, text=True)
    return r.stdout.strip()

def load(path):
    text = path.read_text(encoding="utf-8"); quote = lambda b: " ".join(l[1:].strip() for l in b.splitlines() if l.startswith(">"))
    style, pics = "", {}
    for name, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", text, re.S | re.M):
        name = name.strip(); opt = {k.lower(): v for k, v in re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*$", body, re.M)}
        if name.lower().startswith("style block"): style = quote(body); continue
        if not quote(body): sys.exit(f"{name}: no prompt found. Start each line of the prompt with >")
        odd = [k for k in opt if k not in ("ratio", "refs", "style")]
        if odd: sys.exit(f"{name}: unknown option {', '.join(odd)}. Use ratio, refs or style.")
        pics[name] = {"prompt": quote(body), "ratio": opt.get("ratio", "3:4"), "style": opt.get("style", "yes").lower() != "no",
                      "refs": [path.parent / r.strip() for r in opt.get("refs", "").split(",") if r.strip()]}
    for p in pics.values(): p["prompt"] += f"\n\n{style}" if p["style"] and style else ""
    return pics

def data_url(p): return f"data:{mimetypes.guess_type(p.name)[0] or 'image/png'};base64,{base64.b64encode(p.read_bytes()).decode()}"

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("prompts", type=Path); a.add_argument("--only", help="comma-separated picture names (default: all)")
    a.add_argument("--models", default="gpt"); a.add_argument("--takes", type=int, default=1)
    a.add_argument("--cap", type=float, default=2.0, help="refuse to start a run that could cost more than this many dollars")
    a.add_argument("--dry-run", action="store_true"); o = a.parse_args()
    if not o.prompts.is_file(): sys.exit(f"No prompts file at {o.prompts}")
    pics = load(o.prompts); split = lambda v: [x.strip() for x in v.split(",") if x.strip()]; names = split(o.only) if o.only else list(pics); models = split(o.models)
    bad = [n for n in names if n not in pics] + [m for m in models if m not in MODELS]
    if bad or not names: sys.exit(f"Unknown picture or model: {', '.join(bad)}. Pictures: {', '.join(pics)}. Models: {', '.join(MODELS)}")
    for n in names:
        if pics[n]["ratio"] not in SIZES: sys.exit(f"{n}: ratio must be one of {', '.join(SIZES)}")
        for r in pics[n]["refs"]:
            if not r.is_file(): sys.exit(f"{n}: reference image not found: {r}")
            if r.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"): sys.exit(f"{n}: {r.name} cannot be a reference image. Turn it into a PNG with logo_to_png.py.")
    jobs = [(n, m, t) for n in names for m in models for t in range(o.takes)]; most = sum(MODELS[m][3] for _, m, _ in jobs)
    print(f"{len(jobs)} picture(s), usually about ${sum(MODELS[m][2] for _, m, _ in jobs):.2f}, allowing for up to ${most:.2f}" + (f". Over the ${o.cap:.2f} cap for one run, so it would be refused." if most > o.cap else ""))
    if o.dry_run:
        for n, m, _ in jobs: print(f"\n{n} -> {MODELS[m][0]}, {pics[n]['ratio']}, references: {[r.name for r in pics[n]['refs']] or 'none'}\n{pics[n]['prompt']}")
        return
    if most > o.cap: sys.exit(f"That could go over the ${o.cap:.2f} cap. Ask for fewer, or agree a higher --cap with the person paying.")
    key = get_key()
    if not key: sys.exit("No OpenRouter key found. See references/openrouter-setup.md in the skill.")
    out = o.prompts.parent / "pictures"; out.mkdir(exist_ok=True); lock = threading.Lock(); stamp = time.strftime("%m%d-%H%M%S")

    def run(job):
        n, m, t = job; model, settings, *_ = MODELS[m]; p = pics[n]
        body = {"model": model, "prompt": p["prompt"], **settings, **({"size": SIZES[p["ratio"]]} if m in ("gpt", "draft") else {"aspect_ratio": p["ratio"]})}
        if p["refs"]: body["input_references"] = [{"type": "image_url", "image_url": {"url": data_url(r)}} for r in p["refs"]]
        req = urllib.request.Request(f"{BASE}/images", data=json.dumps(body).encode(), headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        start = time.time()
        try:
            with urllib.request.urlopen(req, timeout=600) as r: res = json.load(r)
            img = res["data"][0]; raw = base64.b64decode(img["b64_json"])
        except urllib.error.HTTPError as e:
            try: msg = json.loads(e.read())["error"]["message"]
            except Exception: msg = e.reason
            print(f"FAILED {n} {m}: HTTP {e.code} {msg}", flush=True); return False
        except Exception as e:
            print(f"FAILED {n} {m}: {type(e).__name__} {e}" + (". It may still have been charged: check openrouter.ai/activity before trying again" if "timed out" in str(e) else ""), flush=True); return False
        ext = {"image/jpeg": "jpg", "image/webp": "webp"}.get(img.get("media_type"), "png")
        f = out / f"{n}-{m}-{stamp}-{t + 1}.{ext}"; f.write_bytes(raw); cost = (res.get("usage") or {}).get("cost")
        with lock:
            log = out / "log.csv"; new = not log.exists()
            with log.open("a", newline="") as h:
                w = csv.writer(h)
                if new: w.writerow(["file", "picture", "model", "cost_usd", "seconds"])
                w.writerow([f.name, n, model, cost, round(time.time() - start)])
            print(f"saved {f}  ${cost if cost is not None else '?'}  {time.time() - start:.0f}s", flush=True)
        return True

    with ThreadPoolExecutor(4) as pool: ok = list(pool.map(run, jobs))
    print(f"{sum(ok)} of {len(jobs)} made"); sys.exit(0 if all(ok) else 1)

if __name__ == "__main__": main()
