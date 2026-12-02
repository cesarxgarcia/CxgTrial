#!/usr/bin/env python3
"""Read and capture the local copy of the live cxg site (~/Claude/Portfolio) with headless Chrome.
Starts its own throwaway file server (no dev server needed) and its own Chrome; each run is independent,
so several cases can run at once.

  grab.py text  /confirmo/                       rendered text of the page, in reading order
  grab.py shots /confirmo/ OUTDIR "SELECTOR" [--dsf 3] [--width 1440] [--dark] [--clear] [--pad N]
        captures every element matching SELECTOR, one PNG each (OUTDIR/NNN.png) + OUTDIR/index.json
        (box, data-id, alt, class, nearest heading). --clear makes the ancestors' backgrounds transparent so
        rounded corners come out as alpha. Use "section" with --dsf 1 to look at the page section by section.
  grab.py eval  /confirmo/ "JS expression"       prints the JSON result (runs after load and a full scroll)
Common: --root DIR serves DIR instead of the Portfolio copy (check your own built page with --root ~/Claude/CxgCases); --dark renders the dark theme; --width sets the viewport width (default 1440)."""
import json, subprocess, sys, time, base64, urllib.request, os, shutil, tempfile, threading, socket, io, functools
import http.server, websocket
from PIL import Image

CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = os.path.expanduser("~/Claude/Portfolio")   # --root DIR serves another folder (e.g. ~/Claude/CxgCases to check a built page)

def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p

def serve(root):
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def send_head(self):   # cleanUrls like Vercel: /x -> /x.html or /x/index.html
            p = self.translate_path(self.path)
            if not os.path.exists(p) and os.path.exists(p + ".html"): self.path = self.path.split("?")[0] + ".html"
            return super().send_head()
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv.server_address[1]

def args(argv):
    o = {"dsf": 1.0, "width": 1440, "dark": False, "clear": False, "pad": 0}; pos = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--dsf", "--width", "--pad"): o[a[2:]] = float(argv[i + 1]); i += 2; continue
        if a == "--root": o["root"] = os.path.expanduser(argv[i + 1]); i += 2; continue
        if a == "--js": o["js"] = open(os.path.expanduser(argv[i + 1])).read(); i += 2; continue   # run before capture
        if a in ("--dark", "--clear"): o[a[2:]] = True; i += 1; continue
        pos.append(a); i += 1
    return pos, o

def main():
    pos, o = args(sys.argv[1:])
    mode, path = pos[0], pos[1]
    W = int(o["width"]); D = o["dsf"]
    http_port = serve(o.get("root", ROOT)); port = free_port(); prof = tempfile.mkdtemp()
    p = subprocess.Popen([CH, "--headless=new", "--enable-unsafe-swiftshader", "--hide-scrollbars",
                          f"--window-size={W},1000", f"--remote-debugging-port={port}", f"--user-data-dir={prof}",
                          "--no-first-run", "--no-default-browser-check", "about:blank"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(150):
            try:
                pages = [t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json")) if t["type"] == "page"]
                if pages: break
            except Exception: pass
            time.sleep(0.2)
        ws = websocket.create_connection(pages[0]["webSocketDebuggerUrl"], timeout=180, suppress_origin=True)
        mid = [0]
        def call(method, **params):
            mid[0] += 1; my = mid[0]
            ws.send(json.dumps({"id": my, "method": method, "params": params}))
            while True:
                m = json.loads(ws.recv())
                if m.get("id") == my:
                    if "error" in m: raise RuntimeError(m["error"])
                    return m.get("result", {})
        def ev(js):
            r = call("Runtime.evaluate", expression=js, awaitPromise=True, returnByValue=True)
            if "exceptionDetails" in r: raise RuntimeError(r["exceptionDetails"])
            return r["result"].get("value")
        call("Page.enable"); call("Runtime.enable")
        call("Emulation.setDeviceMetricsOverride", width=W, height=1000, deviceScaleFactor=D, mobile=False)
        call("Emulation.setEmulatedMedia", features=[{"name": "prefers-color-scheme", "value": "dark" if o["dark"] else "light"}])
        theme = "dark" if o["dark"] else "light"
        # the site keeps its theme in localStorage; set it before the page script runs
        call("Page.addScriptToEvaluateOnNewDocument", source=f"try{{localStorage.setItem('theme','{theme}');localStorage.setItem('folio0','{theme}')}}catch(e){{}}")
        call("Page.navigate", url=f"http://127.0.0.1:{http_port}{path}")
        time.sleep(1.5)
        ev("""(async()=>{await document.fonts.ready;
          const H=()=>document.documentElement.scrollHeight;
          for(let y=0;y<H();y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,120));}
          scrollTo(0,0);await new Promise(r=>setTimeout(r,1200));
          await Promise.race([Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r}))),new Promise(r=>setTimeout(r,8000))]);
          return 1})()""")
        if o.get("js"): print("js:", ev(o["js"]))
        if mode == "text":
            print(ev("(document.querySelector('main')||document.body).innerText"))
        elif mode == "eval":
            print(json.dumps(ev(pos[2]), indent=1, ensure_ascii=False)[:200000])
        elif mode == "shots":
            out, sel = pos[2], pos[3]
            os.makedirs(out, exist_ok=True)
            if o["clear"]:
                call("Emulation.setDefaultBackgroundColorOverride", color={"r": 0, "g": 0, "b": 0, "a": 0})
                ev("""(()=>{const st=document.createElement('style');st.textContent='.gx-anc::before,.gx-anc::after{display:none!important}html,body{background:transparent!important}';document.head.append(st);
                  document.querySelectorAll(%s).forEach(e=>{let a=e.parentElement;while(a){a.classList.add('gx-anc');a.style.setProperty('background','transparent','important');a.style.setProperty('box-shadow','none','important');a.style.setProperty('border-color','transparent','important');a=a.parentElement;}});return 1})()""" % json.dumps(sel))
            info = ev("""(()=>[...document.querySelectorAll(%s)].map((e,i)=>{const r=e.getBoundingClientRect();
                let h=e,hd='';while(h&&!hd){let p=h;while(p&&!hd){if(/^H[1-3]$/.test(p.tagName))hd=p.innerText;p=p.previousElementSibling;}h=h.parentElement;}
                return {i,x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height,id:e.dataset.id||e.id||'',alt:e.getAttribute('aria-label')||e.getAttribute('alt')||'',
                cls:(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)||'',heading:(hd||'').slice(0,120),text:(e.innerText||'').slice(0,160)}}))()""" % json.dumps(sel))
            pad = o["pad"]; kept = []
            for it in info:
                if it["w"] < 2 or it["h"] < 2: continue
                clip = {"x": max(0, it["x"] - pad), "y": max(0, it["y"] - pad), "width": it["w"] + 2 * pad, "height": it["h"] + 2 * pad, "scale": 1}
                shot = call("Page.captureScreenshot", format="png", captureBeyondViewport=True, clip=clip)
                fn = f"{it['i']:03d}.png"
                Image.open(io.BytesIO(base64.b64decode(shot["data"]))).save(os.path.join(out, fn))
                it["file"] = fn; kept.append(it)
            json.dump(kept, open(os.path.join(out, "index.json"), "w"), indent=1, ensure_ascii=False)
            print(f"{len(kept)} captures -> {out}")
    finally:
        p.terminate()
        try: p.wait(5)
        except Exception: p.kill()
        shutil.rmtree(prof, ignore_errors=True)

if __name__ == "__main__": main()
