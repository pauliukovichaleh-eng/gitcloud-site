"""Film «Tarcza GitCloud» (warsztat strony, 23.11.2026, #2095; scenariusz od 19.12.2026 pod stronę z incydentami): strona
«Bezpieczeństwo» demo-panelu na fake_sec.py, nagranie CDP screencast jak rolik_panel.py. Scenariusz: ocena i licznik tarczy →
«Czeka na ciebie»: mail z dopłatą do przesyłki i czat «własny kurier» rozwinięte (powód, nadawca, przyciski) → kontrole, tarcza
wiadomości z listami phishingu → dziennik tarczy. Ochrona mieszkania i klucz Face ID ukryte (TARCZA_CSS).
Panel na innym porcie: drugi argument, np. http://my.gitcloud.pl:18933."""
import sys, os, json, base64
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rolik_common import init, CYR, koduj, DARK, TARCZA_CSS
out, base = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "http://my.gitcloud.pl:18932"
os.makedirs(out + "/frames", exist_ok=True)
frames, errs, cyr = [], [], {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--host-resolver-rules=MAP my.gitcloud.pl 127.0.0.1"])
    ctx = b.new_context(viewport={"width": 1280, "height": 720}, **DARK)
    ctx.add_cookies([{"name": "gc_lang", "value": "pl", "url": base}])
    ctx.add_init_script(init(css=TARCZA_CSS))
    pg = ctx.new_page()
    pg.on("console", lambda m: m.type == "error" and errs.append(m.text[:120]))
    pg.on("response", lambda r: r.status >= 400 and errs.append(f"{r.status} {r.url}"))
    pg.goto(base + "/bezopasnost", wait_until="networkidle"); pg.wait_for_timeout(1500)
    pg.mouse.move(1300, 200); pg.wait_for_timeout(400)
    cdp = ctx.new_cdp_session(pg)
    t0 = [None]

    def on_frame(ev):
        cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]})
        ts = ev["metadata"]["timestamp"]
        if t0[0] is None:
            t0[0] = ts
        fn = f"{out}/frames/{len(frames):05d}.jpg"
        open(fn, "wb").write(base64.b64decode(ev["data"]))
        frames.append((ts - t0[0], fn))
    cdp.on("Page.screencastFrame", on_frame)

    def mv(x, y, steps=18): pg.mouse.move(x, y, steps=steps)
    def scroll(y, ms=900): pg.evaluate(f"window.scrollTo({{top:{y},behavior:'smooth'}})"); pg.wait_for_timeout(ms)
    def check(tag): cyr[tag] = pg.evaluate(CYR)
    def top(sel): return pg.evaluate(f"document.querySelector({json.dumps(sel)}).getBoundingClientRect().top + scrollY")
    def go(sel, wait=1200):
        el = pg.locator(sel).first; bb = el.bounding_box()
        mv(bb["x"] + min(bb["width"] / 2, 420), bb["y"] + min(bb["height"] / 2, 20), 22); pg.wait_for_timeout(150)
        el.click(); pg.wait_for_timeout(wait)

    cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "maxWidth": 1280, "maxHeight": 720, "everyNthFrame": 1})
    pg.wait_for_timeout(1200)
    mv(640, 210, 26); pg.wait_for_timeout(1400); check("ocena")                     # ocena 93 i «Tarcza 2»
    mv(1080, 230, 20); pg.wait_for_timeout(1200)
    zhdut = "[data-key=sec-zhdut] details[data-key^='shield:']"
    go(f"{zhdut} >> nth=0 >> summary", 2600); check("mail")                          # dopłata do przesyłki
    go(f"{zhdut} >> nth=0 >> summary", 700)
    go(f"{zhdut} >> nth=1 >> summary", 2600); check("czat")                          # własny kurier
    go(f"{zhdut} >> nth=1 >> summary", 700)
    go("details[data-key='kontrol:checks'] > summary", 1300)
    scroll(top("[data-key=sec-kontrol]") - 90, 1200); check("kontrole")
    go("details[data-key='chk:Щит входящих'] > summary", 2600); check("listy")
    go("details[data-key='kontrol:checks'] > summary", 900)
    go("details[data-key='vid:shield'] > summary", 900)
    scroll(top("[data-key=sec-zhurnal]") - 90, 1300); mv(700, 400, 26); pg.wait_for_timeout(1800); check("dziennik")
    cdp.send("Page.stopScreencast"); pg.wait_for_timeout(200)
    b.close()
json.dump({"frames": frames, "errs": errs, "cyr": cyr}, open(out + "/meta.json", "w"), ensure_ascii=False, indent=0)
print("frames", len(frames), "dur", round(frames[-1][0], 2)); print("errs", errs); print("cyr", cyr)
if any(cyr.values()) or errs:
    sys.exit("cyrylica albo błędy w kadrze: bez kodowania")
koduj(out, "tarcza")
