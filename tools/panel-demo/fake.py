"""Выдуманные данные для демо-панели (06.11.2026): журнал дел агентов на польском, без реальных систем и людей."""
import random
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

R = random.Random(437)
NOW = datetime.now(timezone.utc)
T = {
    "tony": [("fix", "Restart usługi app-web po alarmie pamięci", "ndfix", "Pamięć wróciła do 41 %"),
             ("check", "Kopie zapasowe bazy: test odtworzenia", "night", "Odtworzenie w 3 min 12 s, sumy zgodne"),
             ("fix", "Wyczyszczony katalog tymczasowy przeglądarki", "logdoctor", "Zwolnione 2,1 GB"),
             ("check", "Certyfikaty TLS: ważność", "night", "Wszystkie ważne ponad 30 dni"),
             ("fix", "Rotacja dzienników usługi automatyzacji", "logdoctor", "Dziennik z 1,4 GB do 120 MB"),
             ("check", "Aktualizacje pakietów na serwerze testowym", "night", "12 pakietów, bez restartu"),
             ("decide", "Alarm obciążenia CPU: chwilowy, bez akcji", "ndfix", "Skok 3 min przy kompilacji"),
             ("fix", "Ponowione zadanie harmonogramu: raport dzienny", "night", "Raport gotowy o 05:12"),
             ("handoff", "Dysk zewnętrzny: wymiana wymaga człowieka", "ndfix", "Karta w panelu z wariantami")],
    "sally": [("check", "Przegląd skrzynki: 9 wiadomości", "sally", "2 sprawy do kalendarza, reszta archiwum"),
              ("send", "Przypomnienie o terminie płatności faktury testowej", "sally", "Termin w panelu"),
              ("decide", "Spotkanie przeniesione na czwartek 10:00", "sally", "Kalendarz zaktualizowany"),
              ("check", "Uzgodnienie wydatków miesiąca", "sally", "Zgodne z wyciągiem, 0 różnic"),
              ("close", "Zamknięta sprawa: odnowienie domeny demo", "sally", "Opłacone, ważne do 2027"),
              ("send", "Poranne podsumowanie dnia", "sally", "6 punktów, 1 do decyzji"),
              ("handoff", "Wybór oferty hostingu: dwa warianty", "sally", "Karta decyzji w panelu")],
    "buzz": [("check", "Przegląd zależności: 4 repozytoria", "buzz", "2 aktualizacje bezpieczeństwa"),
             ("decide", "Propozycja: cache zapytań panelu", "buzz", "Rada agentów: tak, 3 z 3"),
             ("fix", "Aktualizacja biblioteki HTTP w repozytorium demo", "buzz", "Testy zielone, 41 z 41"),
             ("check", "Nocny przegląd kodu", "review", "Znaleziska 2, naprawione 2"),
             ("fix", "Szybsza strona statusu: 4,7 s do 0,3 s", "buzz", "Pomiar przed i po w dzienniku"),
             ("handoff", "Migracja bazy na nową wersję: zgoda właściciela", "buzz", "Karta z planem i ryzykiem")],
}
ACTIONS = []
_id = 1
for d in range(14):
    for agent, pool in T.items():
        for _ in range(R.choice([1, 2, 2, 3, 3, 4]) if agent != "buzz" else R.choice([0, 1, 1, 2])):
            kind, title, src, res = R.choice(pool)
            at = (NOW - timedelta(days=d)).replace(hour=R.choice([2, 3, 4, 6, 7, 9, 11, 14, 16, 19, 22]), minute=R.randrange(60))
            if at > NOW:
                at -= timedelta(hours=12)
            ok = None if kind == "handoff" else (False if R.random() < 0.06 else True)
            ACTIONS.append({"id": _id, "at": at, "agent": agent, "kind": kind, "title": title, "why": "", "result": res,
                            "ok": ok, "source": src, "ref": "", "steps": []})
            _id += 1
for i, (ag, k) in enumerate([("tony", 0), ("sally", 0), ("tony", 3), ("buzz", 1), ("sally", 5)]):
    kind, title, src, res = T[ag][k]
    ACTIONS.append({"id": _id + i, "at": NOW - timedelta(minutes=7 + 9 * i), "agent": ag, "kind": kind, "title": title,
                    "why": "", "result": res, "ok": True, "source": src, "ref": "", "steps": []})
ACTIONS.sort(key=lambda a: a["at"], reverse=True)


def _since(h):
    return [a for a in ACTIONS if a["at"] > NOW - timedelta(hours=h)]


# 02.12.2026: «Automatyzacja» (zadania systemd z jednego pliku TOML, timery hosta) — wymyślone zadania bez prywatnych (finanse, dom)
JOBS = [  # (id, tytuł, kategoria, timing, czas s, kody z 7 dni od najnowszego)
    ("backup_postgres", "Kopia bazy PostgreSQL", "kopie", {"hours": [0], "minutes": [5]}, 94, [0] * 7),
    ("restore_check", "Test odtworzenia kopii", "kopie", {"hours": [3], "minutes": [30]}, 212, [0] * 7),
    ("drive_backup", "Kopia plików na dysk zewnętrzny", "kopie", {"hours": [1], "minutes": [20]}, 123, [0] * 7),
    ("retention", "Sprzątanie starych danych", "dane", {"hours": [3], "minutes": [45]}, 38, [0] * 7),
    ("docs_enrich", "Opis nowych dokumentów", "dane", {"hours": [2], "minutes": [30]}, 61, [0] * 7),
    ("collect_host", "Metryki hosta do bazy", "infra", {"minutes": [0, 15, 30, 45]}, 4, [0] * 672),
    ("docker_updates", "Aktualizacje kontenerów", "infra", {"hours": [5], "minutes": [15]}, 47, [0] * 7),
    ("tls_check", "Ważność certyfikatów TLS", "infra", {"hours": [7], "minutes": [0]}, 3, [0] * 7),
    ("shield_av", "Skan antywirusowy załączników", "infra", {"minutes": [0, 30]}, 9, [0] * 336),
    ("mail_sync", "Synchronizacja poczty", "lacznosc", {"minutes": [0, 10, 20, 30, 40, 50]}, 7, [0] * 600 + [75] + [0] * 407),
    ("mail_route", "Sortowanie poczty", "lacznosc", {"minutes": [0, 30]}, 5, [0] * 336),
    ("calendar_sync", "Synchronizacja kalendarza", "lacznosc", {"minutes": [5, 35]}, 3, [0] * 336),
    ("code_review", "Nocny przegląd kodu", "agenci", {"hours": [4], "minutes": [0]}, 486, [0] * 7),
    ("news", "Przegląd wiadomości branżowych", "agenci", {"hours": [6], "minutes": [10]}, 74, [0] * 7),
]
TIMERS = [  # (jednostka, uruchamia, zakres, za ile min następne, ile min temu poprzednie)
    ("decide-writer.timer", "decide-writer.service", "user", 3, 2), ("client-reply.timer", "client-reply.service", "user", 4, 1),
    ("tony-watch.timer", "tony-watch.service", "user", 6, 4), ("heavy-guard.timer", "heavy-guard.service", "user", 1, 1),
    ("workshop@agents.timer", "workshop@agents.service", "user", 14, 6), ("gc-sync-check.timer", "gc-sync-check.service", "user", 37, 23),
    ("memory-commit.timer", "memory-commit.service", "user", 52, 8), ("kb-eval.timer", "kb-eval.service", "user", 820, 620),
    ("night-service.timer", "night-service.service", "user", 900, 540), ("offsite-backup.timer", "offsite-backup.service", "system", 1010, 430),
]


LOC = NOW.astimezone(ZoneInfo("Europe/Warsaw"))   # harmonogram w czasie lokalnym serwera


def _jobs(s, params):
    if s.startswith("select e.event_id"):
        out = []
        for jid, title, cat, timing, el, codes in JOBS:
            last = (NOW - timedelta(minutes=R.randrange(2, 9))) if "minutes" in timing and "hours" not in timing else \
                LOC.replace(hour=timing["hours"][0], minute=timing["minutes"][0], second=0) - timedelta(days=0 if LOC.hour > timing["hours"][0] else 1)
            out.append({"event_id": jid, "title": title, "category": cat, "enabled": True, "timing": timing, "notes": "",
                        "started_at": last, "elapsed_s": el * R.uniform(.85, 1.15), "code": codes[0], "description": "",
                        "n7": len(codes), "err7": sum(c not in (0, 75) for c in codes), "tmp7": codes.count(75)})
        return out
    if s.startswith("select r.event_id"):
        return [{"event_id": "mail_sync", "title_ru": "Synchronizacja poczty", "started_at": NOW - timedelta(days=2, hours=5, minutes=17),
                 "elapsed_s": 30.0, "code": 75, "description": "Chwilowy błąd serwera poczty (503), ponowione za 10 min"}]
    if s.startswith("select max(synced_at)"):
        return [{"t": NOW - timedelta(minutes=3)}]
    return []


def rows(sql, params=None):
    s = " ".join(sql.split()).lower()
    if "from automation_events" in s or "from automation_job_runs" in s:
        return _jobs(s, params)
    if "from agent_actions" not in s:
        return None
    if "select a.agent, a.kind, a.ok" in s:   # od 23.12.2026 zapytanie zaczyna się od WITH
        return [{**a, "solved": a["ok"] is False} for a in _since(24)]
    if "where agent = %s" in s:
        ag, days = params
        return [a for a in _since(24 * int(days)) if a["agent"] == ag]
    if "count(*) filter (where kind = 'handoff')" in s:   # 14.11.2026: samodzielność (reliability.autonomy), 7 dni i poprzednie 7
        out = {}
        for a in _since(24 * 14):
            r = out.setdefault((a["agent"], a["at"] > NOW - timedelta(days=7)), {"n": 0, "failed": 0, "owner": 0})
            r["n"] += 1
            r["failed"] += a["ok"] is False
            r["owner"] += a["kind"] == "handoff"
        return [{"agent": ag, "now": now, **v} for (ag, now), v in out.items()]
    if s.startswith("select kind, ok, count(*)"):
        from collections import Counter
        c = Counter((a["kind"], a["ok"]) for a in _since(24))
        return [{"kind": k, "ok": o, "n": n} for (k, o), n in c.items()]
    if "ok is false" in s:
        return [a for a in _since(24) if a["ok"] is False][:1]
    if "agent = 'tony'" in s:
        return [a for a in _since(24) if a["agent"] == "tony"]
    return []


def patch():
    from gitcloud_ai import sources
    sources.netdata_active = lambda *a, **k: []
    sources.netdata_log = lambda *a, **k: []
    ts = NOW.timestamp()
    sources.timers = lambda: [{"scope": sc, "unit": u, "activates": a, "next": ts + n * 60, "last": ts - l * 60, "failed": False}
                              for u, a, sc, n, l in sorted(TIMERS, key=lambda t: t[3])]
    from gitcloud_ai import nav, nowhud
    nowhud.now_important = lambda *a, **k: {"show": False, "items": []}
    nav.personal_line = lambda *a, **k: [{"lvl": "ok", "text": "✓ Всё спокойно", "href": "/", "kind": ""}]
    # 12.11.2026: warsztaty czytają prawdziwy stan z dysku (kręgi Claude, pomiary) — w demo ich nie ma
    from gitcloud_ai import workshop
    workshop.view = lambda *a, **k: None
    # 27.11.2026: Infra › ćwiczenia „żywe awarie” — usługi i czasy jak w prawdziwym przebiegu 20.11 (20.11 22:30; bez usługi finansów, prywatnej)
    from gitcloud_ai import infra
    infra.live_drill = lambda: {"at": 1795210221, "bad": [], "rows": [
        {"name": n, "ok": True, "secs": t, "note": f"поднялась сама за {t} с"}
        for n, t in (("caddy", 4), ("gitcloud-ai", 6), ("agent", 6), ("gc-bus-pg", 30), ("postgresql", 11), ("nginx", 5),
                     ("notify-router", 17), ("llm-gateway", 6))]}
    # 27.11.2026: Agenci › Ćwiczenia — prawdziwy plan i dziennik ćwiczeń serwera Sally, bez prywatnych usług (finanse, światło i ochrona domu)
    PRYW = {"kill:bank", "kill:stem"}
    # 06.12.2026: panel czyta plan i dziennik jednym infra.ucheniya() (zakładka i tabela Infry), więc podmieniamy właśnie je
    _uch_real = infra.ucheniya

    def _uch():
        pl, log = _uch_real()
        for s in pl:
            s["sc"] = [c for c in s["sc"] if c["id"] not in PRYW]
        return pl, [r for r in log if r["sc"] not in PRYW]
    infra.ucheniya = _uch
    # 08.12.2026: tabele «Choroby» i «Wirusy tarczy» zakładki — stan szczepów z 08.12 po polsku (fake_szczepy.py), nie pliki serwera
    import fake_szczepy
    from gitcloud_core import bolezni, virusy
    bolezni.chitat = lambda *a, **k: fake_szczepy.bolezni()
    virusy.chitat = fake_szczepy.virusy
    workshop.claude_rows = lambda *a, **k: []
