#!/usr/bin/env python3
"""Set headline, small text and logo over finished pictures, export PNGs, and measure whether the text is readable.

  python3 make_posters.py posters.json                 every poster
  python3 make_posters.py posters.json --only treadmill    one poster

posters.json (paths are relative to it):
{ "font": "brand/Font.woff2",            optional, a variable or bold font file; default is a system sans
  "left": "What the brand does",         optional small text, top left; can also be set per poster
  "right": "brand.com",                  optional small text, top right; can also be set per poster
  "posters": [ { "name": "treadmill", "picture": "pictures/treadmill-gpt-1.png", "headline": "Purchased January.",
      "ratio": "3:4",                    3:4, 4:5, 1:1 or 9:16
      "ink": "#fff",                     text colour
      "sub": "", "foot": "",             optional line under the headline; optional small text, bottom right
      "logo": "brand/logo-white.svg",    optional, top centre; leave out when the logo is inside the picture
      "headline_px": 64, "headline_top": 206,  optional size and position in px
      "extra": "" } ] }    extra: any HTML placed over the picture; give its text data-t to have it checked

Writes posters/NAME.png at twice the listed size, and posters/NAME.html. Needs Chrome, Chromium or Edge.
"""
import argparse, base64, html, json, mimetypes, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SIZES = {"3:4": (1080, 1440, 60, 206, 60), "4:5": (1080, 1350, 56, 176, 60), "1:1": (1080, 1080, 48, 140, 60), "9:16": (1080, 1920, 270, 390, 360)}  # w, h, top row, headline, foot; a story keeps clear of the app's own buttons
CSS = """*{margin:0;box-sizing:border-box}html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;background:#000}
body{position:relative;color:%(ink)s;font-family:Brand,"Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
#bg{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:bottom}
.s{position:absolute;font-size:25px;font-weight:500;line-height:1.2;letter-spacing:-.01em}.l{left:64px;top:%(top)dpx}.r{right:64px;top:%(top)dpx}.f{right:64px;bottom:%(foot)dpx}
#logo{position:absolute;top:%(ltop)dpx;left:50%%;transform:translateX(-50%%);height:50px}
#h{position:absolute;top:%(htop)dpx;left:64px;right:64px;text-align:center}#h h1{display:inline-block;font-size:%(px)dpx;font-weight:600;line-height:1.08;letter-spacing:-.035em;text-wrap:balance}
#h p{margin-top:20px}#h p span{font-size:32px;font-weight:500;line-height:1.3;letter-spacing:-.01em}"""
CHECK = """addEventListener('load',()=>{if(location.hash!=='#check')return;const i=document.getElementById('bg');
const W=document.body.offsetWidth,H=document.body.offsetHeight,c=new OffscreenCanvas(W,H).getContext('2d'),k=Math.max(W/i.naturalWidth,H/i.naturalHeight),w=i.naturalWidth*k,h=i.naturalHeight*k;c.drawImage(i,(W-w)/2,H-h,w,h);
const L=(r,g,b)=>{const f=v=>(v/=255)<=.04045?v/12.92:((v+.055)/1.055)**2.4;return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const out=[...document.querySelectorAll('[data-t]')].map(e=>{const b=e.getBoundingClientRect(),s=getComputedStyle(e),t=L(...s.color.match(/[\\d.]+/g).map(Number)),fs=parseFloat(s.fontSize);
const x=Math.max(0,b.x|0),y=Math.max(0,b.y|0),d=c.getImageData(x,y,Math.max(1,Math.min(W-x,b.width|0)),Math.max(1,Math.min(H-y,b.height|0))).data,q=[];
for(let n=0;n<d.length;n+=28){const p=L(d[n],d[n+1],d[n+2]);q.push((Math.max(t,p)+.05)/(Math.min(t,p)+.05))}q.sort((a,b)=>a-b);
return{text:e.innerText.replace(/\\s+/g,' ').slice(0,40),px:fs,contrast:+q[q.length*.05|0].toFixed(1),need:fs>=60?3:4.5,inside:b.x>=44&&b.right<=W-44&&b.y>=40&&b.bottom<=H-40}});
document.documentElement.innerHTML='<pre id=r>'+btoa(unescape(encodeURIComponent(JSON.stringify(out))))+'</pre>'})"""

def browser():
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"):
        if shutil.which(c): return shutil.which(c)
    pf = [os.environ.get(k, "") for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              *(f"{d}/{x}" for d in pf if d for x in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"))]:
        if Path(p).exists(): return p
    sys.exit("Chrome, Chromium or Edge is needed to export the posters, and none was found.")

def data(p):
    if not p.is_file(): sys.exit(f"File not found: {p}")
    return f"data:{mimetypes.guess_type(p.name)[0] or 'application/octet-stream'};base64,{base64.b64encode(p.read_bytes()).decode()}"

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("spec", type=Path); a.add_argument("--only"); o = a.parse_args()
    spec = json.loads(o.spec.read_text(encoding="utf-8")); root = o.spec.resolve().parent; out = root / "posters"; out.mkdir(exist_ok=True)
    items = [p for p in spec["posters"] if not o.only or p["name"] in o.only.split(",")]
    if not items: sys.exit(f"No such poster. Available: {', '.join(p['name'] for p in spec['posters'])}")
    exe, bad, todo = browser(), 0, []; font = f"@font-face{{font-family:Brand;src:url({data(root / spec['font'])});font-weight:100 900}}" if spec.get("font") else ""
    for p in items:
        w, h, top, htop, foot = SIZES[p.get("ratio", "3:4")]; get = lambda k: p.get(k, spec.get(k, ""))
        css = font + CSS % {"w": w, "h": h, "ink": p.get("ink", "#fff"), "top": top, "ltop": top - 11, "foot": foot, "htop": p.get("headline_top", htop), "px": p.get("headline_px", 64)}
        t = lambda c, k: f'<div class="s {c}" data-t>{html.escape(get(k))}</div>' if get(k) else ""
        logo = f'<img id="logo" alt="" src="{data(root / p["logo"])}">' if p.get("logo") else ""
        sub = f'<p><span data-t>{p["sub"]}</span></p>' if p.get("sub") else ""
        page = f'<!DOCTYPE html><meta charset="utf-8"><title>{html.escape(p["name"])}</title><style>{css}</style><img id="bg" alt="" src="{data(root / p["picture"])}">{p.get("extra", "")}{t("l", "left")}{logo}{t("r", "right")}<div id="h"><h1 data-t>{p.get("headline", "")}</h1>{sub}</div>{t("f", "foot")}<script>{CHECK}</script>'
        f = out / f"{p['name']}.html"; f.write_text(page, encoding="utf-8"); png = f.with_suffix(".png"); png.unlink(missing_ok=True)
        todo.append((p["name"], f, png, w, h))

    def chrome(f, w, h, url, *flags):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as u:
            return subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={u}", f"--window-size={w},{h}", *flags, url],
                                  capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90).stdout
    def check(f, w, h):  # a second try covers a browser that was slow to start
        for _ in range(2):
            m = re.search(r'<pre id="r">([A-Za-z0-9+/=]*)</pre>', chrome(f, w, h, f.as_uri() + "#check", "--dump-dom"))
            if m: return json.loads(base64.b64decode(m[1]))

    with ThreadPoolExecutor(3) as pool:  # three browsers at a time is safe on a small laptop
        shots = [pool.submit(chrome, f, w, h, f.as_uri(), "--force-device-scale-factor=2", f"--screenshot={png}") for _, f, png, w, h in todo]
        checks = [pool.submit(check, f, w, h) for _, f, _, w, h in todo]
    for (name, f, png, w, h), shot, res in zip(todo, shots, checks):
        if not png.is_file(): print(f"FAILED {name}: the browser made no picture"); bad += 1; continue
        print(png); found = res.result()
        if not found: print("  text check did not run: measure contrast another way"); bad += 1; continue
        for r in found:
            why = [x for x in (r["contrast"] < r["need"] and f"contrast {r['contrast']} is under {r['need']}", r["px"] < 24 and f"{r['px']:.0f}px is under 24px", not r["inside"] and "too close to the edge") if x]
            bad += bool(why); print(f"  {'FIX' if why else 'ok '} {r['text']!r}  {r['contrast']}:1  {r['px']:.0f}px" + (f"  <- {'; '.join(why)}" if why else ""))
    print("All text checks passed." if not bad else f"{bad} thing(s) to fix."); sys.exit(1 if bad else 0)

if __name__ == "__main__": main()
