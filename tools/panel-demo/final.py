"""Zrzuty demo-panelu na stronę: polskie napisy, ukryte prywatne elementy, kadry, kontrola cyrylicy w kadrze (rolik_common.py)."""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rolik_common import PL, TR, HIDE, CYR, DARK, TARCZA_CSS
base, out = sys.argv[1], sys.argv[2]   # [modele]
JEZYK = os.environ.get("JEZYK", "pl")   # 16.12.2026: okładki EN/RU; panel zna te języki, polskie zamiany tylko dla pl
if JEZYK == "en":   # napisy, których panel jeszcze nie ma po angielsku
    PL = [["меньше: ", "least: "], ["вызовы", "calls"], ["ответов", "answers"], ["сломано", "broken"], ["отказов", "refusals"],
          ["Лимиты и маршруты", "Limits and routes"], ["Расход", "Spend"], ["Прогоны", "Runs"]]
elif JEZYK == "ru":
    PL = []
SHOTS = [  # (имя, путь, ширина, высота, высота кадра)
    ("panel-agenci", "/agenty", 1440, 900, 790),
    ("panel-tony", "/agenty/tony", 1440, 900, 625),
    ("panel-sally", "/agenty/sally", 1440, 900, 640),
    ("panel-agenci-tel", "/agenty", 390, 844, 844),
    ("panel-tony-tel", "/agenty/tony", 390, 844, 720),   # 27.12.2026: kadr kończy się nad harmonogramem (prawdziwe zadania)
    ("panel-sally-tel", "/agenty/sally", 390, 844, 730),
]
MODELE = [("panel-modele", "/ai-router", 1440, 1000, 985), ("panel-modele-tel", "/ai-router", 390, 844, 844)]
# круг 19: пульт Claude на Главной — карточки «Решения» (fake_dec.py); кадр = сам виджет, ("sel", раскрыть, ширина)
DECYZJE = [("panel-decyzje", "/", 1440, 1000, 0), ("panel-decyzje-szczegoly", "/", 1440, 1000, 0), ("panel-decyzje-tel", "/", 390, 844, 0),
           ("panel-decyzje-szczegoly-tel", "/", 390, 844, 0)]
# 18.11.2026: strona «Bezpieczeństwo» na fake_sec.py — ocena, tarcza wiadomości, dziennik złapanych
TARCZA = [("tarcza-panel", "/bezopasnost", 1440, 1000, 1000), ("tarcza-tel", "/bezopasnost", 390, 844, 844),
          ("tarcza-listy", "/bezopasnost", 1440, 1000, -1),
          ("tarcza-listy-tel", "/bezopasnost", 390, 844, -1)]   # -1: kadr samej kontroli «Tarcza wiadomości» (listy phishingu)
# 21.12.2026 (#4031): karta „Panel operacyjny” na telefonie = jedna karta decyzji (pytanie agenta z wariantami), 2:1;
# pytania z fake_dec.py są po polsku, więc dla EN/RU podmieniane na zrzucie
KARTA_PYTANIE = {
    "en": [["Migracja bazy demo na PostgreSQL 18\\?", "Move the demo database to PostgreSQL 18?"], ["Tak, w niedzielę", "Yes, on Sunday"],
           ["Za tydzień", "In a week"], ["Nie teraz", "Not now"]],
    "ru": [["Migracja bazy demo na PostgreSQL 18\\?", "Перевести демо-базу на PostgreSQL 18?"], ["Tak, w niedzielę", "Да, в воскресенье"],
           ["Za tydzień", "Через неделю"], ["Nie teraz", "Не сейчас"]],
}
def okladka_tel(pg, tlo, path):
    """Kadr 2:1 (1280×640) karty na telefonie: klucz z legendą z lewej pod etykietą kategorii karty (ok. 21 % wysokości,
    po rosyjsku do 57 % szerokości), pierścień z prawej na całą wysokość."""
    from PIL import Image
    part = {}
    for sel in (".gc-orbit-svg", ".gc-orbit-key"):
        r = pg.evaluate("s => { const b = document.querySelector(s).getBoundingClientRect(); return {x: b.left - 6, y: b.top + scrollY - 6, width: b.width + 12, height: b.height + 12}; }", sel)
        pg.screenshot(path=f"{path}{sel.replace('.gc-orbit', '')}.png", clip=r, full_page=True)
        part[sel] = Image.open(f"{path}{sel.replace('.gc-orbit', '')}.png").convert("RGB")
    W, H, m, top = 1280, 640, 26, 150
    key = part[".gc-orbit-key"]; k = (H - top - m) / key.height
    key = key.resize((round(key.width * k), H - top - m), Image.LANCZOS)
    R = min(H - 2 * m, W - key.width - 3 * m)
    ring = part[".gc-orbit-svg"].resize((R, R), Image.LANCZOS)
    kadr = Image.new("RGB", (W, H), tlo)
    kadr.paste(key, (m, top))
    rx = key.width + 2 * m   # prawa kolumna
    kadr.paste(ring, (rx + (W - m - rx - R) // 2, (H - R) // 2))
    return kadr

mode = sys.argv[3] if len(sys.argv) > 3 else ""
if mode == "modele":   # круг 17: страница «Модели» на fake_llm.py
    SHOTS = MODELE
elif mode == "decyzje":
    SHOTS = DECYZJE
elif mode == "tarcza":
    SHOTS = TARCZA
elif mode == "karta":
    SHOTS = [("panel-okladka-tel" + ("" if JEZYK == "pl" else f"-{JEZYK}"), "/", 390, 844, 0)]
elif mode == "faceid":   # 27.11.2026: karta strażnika (panel z DEMO_GUARD=1), jasny motyw, szczegóły rozwinięte
    SHOTS = [("decyzje-faceid", "/", 1440, 1000, 0), ("decyzje-faceid-tel", "/", 390, 844, 0)]
elif mode == "tony":   # 06.12.2026: karta Tony na telefonie (post LinkedIn o nocnych ćwiczeniach), ton przez JASNY=1
    SHOTS = [("panel-tony-tel", "/agenty/tony", 390, 844, 844)]
elif mode == "uczenia":   # 27.11.2026: Infra › Usługi › ćwiczenia „żywe awarie” (fake.py), jasny ton, sekcja rozwinięta
    SHOTS = [("infra-uczenia", "/infra", 1440, 1000, 0), ("infra-uczenia-tel", "/infra", 390, 844, 0)]
elif mode == "cwiczenia":   # 27.11.2026: Agenci › zakładka «Ćwiczenia» (fake.py: prawdziwy plan i dziennik), jasny ton, cała zakładka
    SHOTS = [("agenci-cwiczenia", "/agenty", 1440, 1000, 0), ("agenci-cwiczenia-tel", "/agenty", 390, 844, 0)]
elif mode == "szczepy":   # 08.12.2026: Agenci › Ćwiczenia — tabele «Choroby» i «Wirusy tarczy» (fake_szczepy.py), telefon, post LinkedIn
    SHOTS = [("szczepy-wirusy-tel", "/agenty", 390, 844, 0), ("szczepy-choroby-tel", "/agenty", 390, 844, 0)]
elif mode == "harmonogram":   # 02.12.2026: «Automatyzacja» — zadania z jednego pliku TOML i timery systemd (fake.py), jasny ton
    SHOTS = [("harmonogram", "/automatyzacja", 1440, 1000, 0), ("harmonogram-tel", "/automatyzacja", 390, 844, 0)]
elif mode == "okladka":   # 02.12.2026: okładka karty „Agenci AI” — blok «Wg agentów» bez nagłówka, w 2x, cały na środku kadru 16:9
    SHOTS = [("agenci-okladka", "/agenty", 1440, 900, 0), ("agenci-okladka-tel", "/agenty", 1440, 900, 0)]
# 07.12.2026 (#3047): karta na telefonie ma 2:1 i ok. 358 px, więc w kadrze komputera legenda miała ok. 5 px. Wersja tel:
# ten sam blok, tylko mniejszy pierścień, większy klucz i ciaśniejsze wiersze (CSS tylko na zrzucie), cały kadr 2:1.
OKLADKA_TEL = """.gc-orbit{grid-template-columns:150px 290px!important; gap:14px!important; justify-content:start!important}
.gc-orbit-key{gap:0!important; zoom:1.15} .gc-okey{grid-template-columns:14px 30px auto 1fr auto!important; grid-template-areas:"ring av name flags n"!important; padding:2px 6px!important}
.gc-okey b{font-size:var(--fs-l)!important} .gc-orbit-legend{padding:8px 0 0 6px!important}"""
LIGHT = ("faceid", "uczenia", "cwiczenia", "harmonogram", "szczepy") + ((mode,) if os.environ.get("JASNY") else ())   # 30.11.2026: JASNY=1 — dowolny tryb w jasnym tonie (posty LinkedIn)
errs, cyr = [], {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--host-resolver-rules=MAP my.gitcloud.pl 127.0.0.1"])
    for name, path, w, h, ch in SHOTS:
        ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 500 else int(os.environ.get("DSF", "1")), **({} if mode in LIGHT else DARK))
        ctx.add_cookies([{"name": "gc_lang", "value": JEZYK, "url": base}])
        # ton tylko w tej przeglądarce (28.11.2026: także ciemny — panel bierze ton ze wspólnego pliku hosta, a nie z motywu
        # systemu, więc same DARK dawały jasny kadr); zapis tonu na serwer (POST /tone) — odcięty, to wspólny plik hosta
        tone = "light" if mode in LIGHT else "dark"
        ctx.add_init_script(f"localStorage.setItem('gc-tone', JSON.stringify({{m: '{tone}', at: 9e12}}))")
        ctx.route("**/tone/**", lambda r: r.abort())
        pg = ctx.new_page()
        pg.on("console", lambda m, n=name: m.type == "error" and errs.append(f"{n}: {m.text[:120]}"))
        pg.on("response", lambda r, n=name: r.status >= 400 and errs.append(f"{n}: {r.status} {r.url}"))
        pg.goto(base + path, wait_until="domcontentloaded"); pg.wait_for_timeout(3000)
        pg.evaluate(TR, PL); pg.wait_for_timeout(300); pg.evaluate(TR, PL); pg.evaluate(HIDE)
        if mode == "tarcza":   # 19.12.2026: dziennik tarczy albo kontrola z listami rozwinięte
            pg.add_style_tag(content=TARCZA_CSS)
            for k in (["kontrol:checks", "chk:Щит входящих"] if ch < 0 else ["vid:shield"]):
                pg.evaluate("k => { document.querySelector(`details[data-key='${k}']`).open = true; }", k); pg.wait_for_timeout(900)
            pg.evaluate(TR, PL)
        if w < 500:   # telefon bez dolnego paska: pokazuje działy prywatne (24.12.2026)
            pg.add_style_tag(content="#gc-tabbar{display:none!important}")
        hs = pg.evaluate("document.documentElement.scrollWidth > innerWidth")
        if mode == "cwiczenia":   # kadr: wszystkie bloki zakładki (na komputerze dwie kolumny, bez pustej pracowni demo)
            pg.add_style_tag(content=".ai-page[data-pane-on][data-pane-on][data-pane-on] > section[data-key=ws-none], #gc-tabbar{display:none!important}")
            pg.evaluate("document.querySelector('[data-pane-btn=e]').click()"); pg.wait_for_timeout(800)
            pg.locator('[data-key=uch-hud]').scroll_into_view_if_needed(); pg.wait_for_timeout(2500); pg.evaluate(TR, PL)
            bb = pg.evaluate("""() => { const r = [...document.querySelectorAll('[data-pane=e]')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect());
              const x = Math.min(...r.map(a => a.left)), y = Math.min(...r.map(a => a.top));
              return {x, y: y + scrollY, width: Math.max(...r.map(a => a.right)) - x, height: Math.max(...r.map(a => a.bottom)) - y}; }""")
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"] - pg.evaluate("scrollY"), "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": max(bb["x"] - 12, 0), "y": bb["y"] - 12, "width": min(bb["width"] + 24, w), "height": bb["height"] + 24}, full_page=True)
        elif mode == "szczepy":   # kadr: jedna tabela; wirusy — strona 2 (v6, który przeszedł 5 razy, i pokonane mutanty)
            pg.add_style_tag(content="#gc-tabbar{display:none!important}")
            pg.evaluate("document.querySelector('[data-pane-btn=e]').click()"); pg.wait_for_timeout(800)
            el = pg.locator("[data-key='tbl:uch-vir']" if "wirusy" in name else "[data-key='tbl:uch-bol']").first
            if "wirusy" in name:
                el.locator("button.gc-page", has_text="2").first.click(); pg.wait_for_timeout(500)
            pg.evaluate(TR, PL); el.scroll_into_view_if_needed(); pg.wait_for_timeout(300); bb = el.bounding_box()
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": bb["x"] - 12, "y": bb["y"] - 12, "width": bb["width"] + 24, "height": bb["height"] + 24})
        elif mode == "harmonogram":   # kadr: cała treść strony (zadania, nieudane, timery) bez paska zakładek
            pg.add_style_tag(content="#gc-tabbar{display:none!important}"); pg.evaluate(TR, PL)
            if w < 500:   # telefon (LinkedIn): bez działu i czasu trwania, żeby harmonogram mieścił się w wierszu; kadr do bloku nieudanych (~4:5)
                pg.add_style_tag(content="#auto-table tr > :nth-child(2), #auto-table tr > :nth-child(5){display:none!important}"); pg.wait_for_timeout(300)
            bb = pg.evaluate("(() => { const r = document.querySelector('.ai-page').getBoundingClientRect(); return {x: r.left, y: r.top + scrollY, width: r.width, height: r.height}; })()")
            if w < 500:
                bb["height"] = pg.evaluate("document.querySelectorAll('.ai-page > section')[1].getBoundingClientRect().bottom + scrollY") - bb["y"] - 6
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": bb["x"] - 12, "y": bb["y"] - 12, "width": bb["width"] + 24, "height": bb["height"] + 24}, full_page=True)
        elif mode == "okladka":
            # Duża karta na komputerze pokazuje środek ok. 1.27:1, na tablecie do 3:1, więc blok (z całą legendą) ma ok. 62 %
            # szerokości kadru; kadr bez ramki i zaokrąglonych rogów bloku, tło dookoła = kolor bloku z rogu zrzutu.
            pg.wait_for_timeout(2500); pg.evaluate(TR, PL)
            if name.endswith("-tel"):
                pg.add_style_tag(content=OKLADKA_TEL); pg.wait_for_timeout(500)
            bb = pg.evaluate("""() => { const s = document.querySelector('section[data-key=day]'), r = s.getBoundingClientRect();
              const h = s.firstElementChild.getBoundingClientRect();
              return {x: r.left + 16, y: h.bottom + scrollY, width: r.width - 32, height: r.bottom - h.bottom - 16}; }""")
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"] - pg.evaluate("scrollY"), "h": bb["height"], "w": w})
            src = f"{out}/{name}-blok.png"
            pg.screenshot(path=src, clip=bb, full_page=True)
            from PIL import Image
            blok = Image.open(src).convert("RGB")
            if name.endswith("-tel"):
                kadr = okladka_tel(pg, blok.getpixel((2, 2)), f"{out}/{name}")
            else:
                blok = blok.resize((800, round(blok.height * 800 / blok.width)), Image.LANCZOS)
                kadr = Image.new("RGB", (1280, 720), blok.getpixel((2, 2)))
                kadr.paste(blok, ((1280 - blok.width) // 2, (720 - blok.height) // 2))
            kadr.save(f"{out}/{name}.png")
        elif mode == "uczenia":
            pg.click('[data-pane-btn="c"]'); pg.wait_for_timeout(600)
            el = pg.locator('[data-mon="drill"]').first
            el.locator('[data-mon-fold]').first.click(); pg.wait_for_timeout(600); pg.evaluate(TR, PL)
            if w < 500:   # telefon: 8 pierwszych usług, bez finansów i scenariuszy jeszcze nieprzetłumaczonych
                el.evaluate("""s => [...s.querySelectorAll('tbody tr')].filter(r => !/[\\u0400-\\u04FF]|finans/i.test(r.textContent) || r.remove())
                  .slice(8).forEach(r => r.remove())""")
                pg.add_style_tag(content="#gc-tabbar{display:none!important}")
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(300); bb = el.bounding_box()
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": bb["x"] - 12, "y": bb["y"] - 12, "width": bb["width"] + 24, "height": bb["height"] + 24})
        elif mode == "karta":
            pg.add_style_tag(content="#gc-tabbar{display:none!important}")
            pg.evaluate(TR, KARTA_PYTANIE.get(JEZYK, [])); el = pg.locator('[data-dq-id="900"]').first
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(300); bb = el.bounding_box()
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            el.screenshot(path=f"{out}/{name}-karta.png")
            from PIL import Image
            karta = Image.open(f"{out}/{name}-karta.png").convert("RGB")
            tlo = karta.getpixel((2, 2))
            # telefon (2:1): pytanie przy dolnej krawędzi, pod etykietą kategorii karty zostaje samo tło
            kadr = Image.new("RGB", (karta.width + 40, (karta.width + 40) // 2), tlo)
            kadr.paste(karta, (20, kadr.height - karta.height - 8))
            kadr.resize((900, 450), Image.LANCZOS).save(f"{out}/{name}.png")
            # komputer (16:9): ta sama karta w całości, pod etykietą (górne 22 % kadru)
            k = min(1200 / karta.width, 530 / karta.height)
            duza = karta.resize((round(karta.width * k), round(karta.height * k)), Image.LANCZOS)
            kadr = Image.new("RGB", (1280, 720), tlo)
            kadr.paste(duza, ((1280 - duza.width) // 2, 160 + (530 - duza.height) // 2))
            kadr.save(f"{out}/{name.replace('-tel', '')}.png")
        elif mode == "faceid":
            el = pg.locator('[data-dq-id="900"]').first
            pg.evaluate("document.querySelector('[data-dq-id=\"900\"] .gc-dq-more').open = true"); pg.evaluate(TR, PL)
            el.scroll_into_view_if_needed(); pg.wait_for_timeout(300); bb = el.bounding_box()
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": bb["x"] - 12, "y": bb["y"] - 12, "width": bb["width"] + 24, "height": bb["height"] + 24})
        elif mode == "decyzje":
            pg.add_style_tag(content="#gc-tabbar{display:none!important}")
            el = pg.locator('[data-key="decide"]').first
            if "szczegoly" in name:   # подробности первой карточки и журнал решений раскрыты
                pg.evaluate("""() => { document.querySelector('[data-key=decide] .gc-dq-more').open = true;
                                       document.querySelector('[data-key=clx-journal]').open = true; }""")   # od 18.12.2026 dziennik stoi niżej, w bloku «razbor», poza kadrem
                s1 = pg.locator('[data-key="cc:s1"]')   # 11.11.2026: rozwinięta sesja w toku — nić sprawy (fake_dec.PLANS)
                if s1.count():
                    s1.first.click(); pg.wait_for_timeout(1200)
                pg.evaluate(TR, PL); pg.wait_for_timeout(400)
            el.scroll_into_view_if_needed(); bb = el.bounding_box()
            sy = pg.evaluate("scrollY"); top = bb["y"] + sy
            if w < 500 and "szczegoly" not in name:   # телефон: только шапка и карточки, до полос лимитов
                lim = pg.evaluate("""() => { const e = [...document.querySelectorAll('[data-key=decide] *')].find(x => /^SESJA|^Sesja/i.test(x.textContent.trim()) && x.children.length < 3);
                  return e ? e.getBoundingClientRect().top + scrollY : 0; }""")
                bb["height"] = (lim - top - 12) if lim > top else min(bb["height"], 1150)
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": bb["x"] - 6, "y": top - 6, "width": bb["width"] + 12, "height": bb["height"] + 12}, full_page=True)
        elif ch < 0:
            el = pg.locator("[data-key='chk:Щит входящих']"); el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
            bb = el.bounding_box(); top = bb["y"] + pg.evaluate("scrollY")
            cyr[name] = pg.evaluate(CYR, {"y": bb["y"], "h": bb["height"], "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": bb["x"] - 12, "y": top - 4, "width": bb["width"] + 24, "height": bb["height"] + 4}, full_page=True)
        else:
            cyr[name] = pg.evaluate(CYR, {"y": 0, "h": ch, "w": w})
            pg.screenshot(path=f"{out}/{name}.png", clip={"x": 0, "y": 0, "width": w, "height": ch})
        if name == "tarcza-panel" and os.environ.get("DSF") == "2":   # okładka karty „Tarcza GitCloud” z tego zrzutu (README)
            from PIL import Image
            Image.open(f"{out}/{name}.png").convert("RGB").crop((184, 308, 2824, 1793)).resize((1280, 720), Image.LANCZOS).save(f"{out}/tarcza-okladka.png")
        print(name, "hscroll:", hs)
        ctx.close()
    b.close()
print("errors:", *errs, sep="\n  ")
print("cyrillic:", cyr)
