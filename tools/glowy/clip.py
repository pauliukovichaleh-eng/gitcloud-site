"""Klatki głów agentów na stronę (public/img/agenci/*.webp, projekty/glowa-*.mp4). Przeniesione 07.11.2026 z
~/exports/agent-faces-2026-11-05/v2/clipgpu.py dla nocnego odświeżania (decyzja #748). Głowa: od 27.11 w rdzeniu,
na http://127.0.0.1:8788: `cd ~/src/gitcloud-core && PYTHONPATH=. python3 -m gitcloud_core.golova serve 8788`. NAGRYWAĆ NA KARCIE GRAFICZNEJ (ANGLE gl-egl, Radeon; Vulkan w headless
nie rysuje), nie SwiftShader. Tony w head.js = „vale”; &nobrowcards=1 (brwi jak w eterze); &tone=dark (19.11 head.js ma skórki
jasnego tonu, a headless Chrome prosi o jasny motyw systemu, a strona pokazuje ciemne). Kadr z ramionami (12.11.2026):
&withbody=1 pokazuje tors, który ?clip chowa; kamera CAM odsunięta tak, by w kwadracie ramiona mieściły się całe, a głowy
wszystkich trzech stały na tej samej wysokości. Porównać klatkę z żywą stroną 127.0.0.1:8770.
Dalej: wyjscie.py składa z klatek WebP, filmy i plakaty.

Клипы эмоций голов для аватаров my.gitcloud.pl (24.10.2026, владелец: «не крутиться — уникальная эмоция каждого,
чтобы выглядели живыми»). head/ на http://127.0.0.1:8788 (python3 -m http.server), Chrome со SwiftShader, ?clip — head.js
отдаёт window.gcMood / gcEmo. Время подменено: requestAnimationFrame и performance.now идут шагами 1/FPS, поэтому
моргания и мимика в клипе — с настоящей скоростью, как бы медленно ни рисовал SwiftShader.
  head-clips.py <who> <папка> [секунд]   → <папка>/<who>_NNN.png; сценарий эмоций — SCRIPT ниже."""
import io
import sys
from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

FPS = 15
CAM = "-0.18,5.6"   # ?cam=y,odległość — ramiona w kadrze 1:1 (domyślna kamera head.js ucina je po bokach)
SCRIPT = {   # (секунда, эмоция) — своя у каждого: Салли тёплая и игривая, Тони уверенный техник, Марк думающий аналитик
    "sally": [(0, "calm"), (1.2, "amused"), (3.6, "playful"), (5.4, "calm")],
    "vale": [(0, "confident"), (1.6, "interested"), (3.4, "thoughtful"), (5.2, "confident")],
    "mark": [(0, "thoughtful"), (1.8, "skeptical"), (3.6, "curious"), (5.4, "thoughtful")],
    # 18.11.2026: Buzz, agent domowy zamiast Marka (spokojny badacz); w head.js to «mark» z ?buzz=1
    "buzz": [(0, "calm"), (1.8, "curious"), (3.6, "thoughtful"), (5.4, "calm")],
}
HEAD = {"buzz": "mark&buzz=1"}   # who na stronie → parametry head.js
# 20.11.2026 (#1899): TONE=light — awatary w jasnym tonie (studio na białym) dla my.gitcloud.pl; domyślnie ciemny jak dotąd
TONE = __import__("os").environ.get("TONE", "dark")
VCLOCK = """(() => {
  let vt = 0; const q = [];
  performance.now = () => vt; const D0 = Date.now(); Date.now = () => D0 + vt;
  window.requestAnimationFrame = (cb) => { q.push(cb); return q.length; };
  window.cancelAnimationFrame = () => {};
  window.__step = (ms) => { vt += ms; const run = q.splice(0); run.forEach((cb) => { try { cb(vt); } catch (e) {} }); };
})();"""

who, out = sys.argv[1], sys.argv[2]
secs = float(sys.argv[3]) if len(sys.argv) > 3 else 6.6
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--headless=new", "--password-store=basic", "--use-angle=gl-egl", "--ignore-gpu-blocklist", "--enable-gpu"])
    pg = b.new_page(device_scale_factor=3, viewport={"width": int(__import__("os").environ.get("SZ","480")), "height": int(__import__("os").environ.get("SZ","480"))})
    pg.set_default_timeout(180000)
    pg.add_init_script(VCLOCK)
    pg.goto(f"http://127.0.0.1:8788/index.html?who={HEAD.get(who, who)}&offline=1&clip=1&withbody=1&cam={CAM}&pr=3&nobrowcards=1&tone={TONE}&mood={SCRIPT[who][0][1]}", wait_until="load")
    for _ in range(600):                                  # загрузка модели: шагаем время, пока голова не готова
        pg.evaluate("window.__step(33)")
        if pg.evaluate("!!window.gcReady"):
            break
        pg.wait_for_timeout(30)
    for _ in range(60):
        pg.evaluate("window.__step(33)")                  # 2 с разгона: моргание, взгляд встают в обычный ход
    # 02.12.2026: gcReady przychodzi przed teksturami, które dociągają się w czasie rzeczywistym (jasny Buzz: 10 pustych
    # klatek na starcie) — czekamy, aż w kadrze pojawi się głowa
    for _ in range(100):
        if ImageStat.Stat(Image.open(io.BytesIO(pg.screenshot())).convert("L").resize((60, 60))).stddev[0] > 3:
            break
        pg.evaluate("window.__step(33)")
        pg.wait_for_timeout(100)
    plan = list(SCRIPT[who])
    n = int(secs * FPS)
    for i in range(n):
        t = i / FPS
        while plan and plan[0][0] <= t:
            pg.evaluate(f"window.gcMood({plan.pop(0)[1]!r})")
        pg.evaluate(f"window.__step({1000 / FPS})")
        pg.screenshot(path=f"{out}/{who}_{i:03d}.png")
    print(who, n, "кадров")
    b.close()
