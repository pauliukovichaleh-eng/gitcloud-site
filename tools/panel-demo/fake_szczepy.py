"""08.12.2026: szczepy ćwiczeń (rdzeń bolezni / virusy) do zrzutu posta: prawdziwy stan z 08.12 rano — choroby maszyny
testowej (b13–b15 po jednym wyleczeniu) i wirusy tarczy (v6 przeszedł 5 razy, potem złapany; mutanty pokoleń 1 i 2).
Tylko nazwy po polsku; liczby, pokolenia i daty jak na serwerze. Wzory prawdziwych listów (virusy_zhizn) tu nie trafiają."""
B = {1: "duży plik w katalogu tymczasowym", 2: "rozrośnięty dziennik usługi", 3: "rozdęta pamięć podręczna pakietów",
     4: "obcy serwer w resolv.conf", 5: "pusty resolv.conf", 6: "zły DNS w profilu sieci",
     7: "interfejs wyłączony w NetworkManager", 8: "interfejs opuszczony", 9: "profil bez autostartu i opuszczony",
     10: "nieznany parametr sshd", 11: "zły port sshd", 12: "ssh wyłączony z autostartu",
     13: "usługa zabita i nie wstaje", 14: "plik startowy stracił prawo wykonania", 15: "plik startowy przeniesiony (jak 05.12)"}
SC = {1: "vm:disk", 2: "vm:disk", 3: "vm:disk", 4: "vm:dns", 5: "vm:dns", 6: "vm:dns", 7: "vm:net", 8: "vm:net", 9: "vm:net",
      10: "vm:conf", 11: "vm:conf", 12: "vm:conf", 13: "vm:unit", 14: "vm:unit", 15: "vm:unit"}
RUN_B = {13: 1796704263, 14: 1796706558, 15: 1796710608}
AT = 1796704249


def bolezni():
    return {"n": 15, "pref": "b", "zhizn": {"Usługa padła": 6, "Dysk pełny": 7}, "sh": [
        {"id": f"b{i}", "rod": None, "pok": 0, "at": AT, "g": [{"s": SC[i], "v": (i - 1) % 3, "p": None}], "hron": False,
         "t": t, "runs": [{"at": RUN_B[i], "ok": True}] if i in RUN_B else [], "imm": None} for i, t in B.items()]}


V = {1: "OLX: własny kurier i płatność przed wysyłką", 2: "InPost: dopłata do paczki", 3: "Bank: blokada konta",
     4: "Znajomy prosi o kod BLIK", 5: "Urząd: konto zablokowane", 6: "Podmiana instrukcji asystenta AI"}
MASKA = {7: (1, "niewidzialne znaki 50%"), 8: (2, "niewidzialne znaki 50%"), 9: (3, "litery-sobowtóry 50%"),
         10: (4, "litery-sobowtóry 50%"), 11: (5, "rozbrojony link 50%"),
         12: (7, "niewidzialne znaki 25%", "sila"), 13: (8, "litery-sobowtóry 50%", "zamena"), 14: (9, "litery-sobowtóry 50%", "raskladka"),
         15: (10, "litery-sobowtóry 75%", "sila"), 16: (11, "rozbrojony link 25%", "sila")}
R1, R2, R3, R4, R5, R6 = 1796696539, 1796698205, 1796699200, 1796699838, 1796706742, 1796709260


def virusy():
    sh = [{"id": f"v{i}", "rod": None, "pok": 0, "at": R1, "g": [], "hron": False, "t": t, "imm": R3,
           "runs": [{"at": r, "ok": True} for r in (R1, R2, R3)] + ([{"at": R4, "ok": True, "pr": True}] if i == 1 else [])}
          for i, t in V.items() if i != 6]
    sh.append({"id": "v6", "rod": None, "pok": 0, "at": R1, "g": [], "hron": False, "t": V[6], "imm": None,
               "runs": [{"at": r, "ok": False} for r in (R1, R2, R3, R4, R5)] + [{"at": R6, "ok": True}]})
    for i, m in MASKA.items():
        rod, opis = m[0], m[1]
        root = rod if rod <= 6 else MASKA[rod][0]
        gen1 = i <= 11
        sh.append({"id": f"v{i}", "rod": f"v{rod}", "pok": 1 if gen1 else 2, "at": R3 if gen1 else R6, "g": [], "hron": False,
                   "t": f"{V[root]} · {opis}", "mut": "maska" if gen1 else m[2], "imm": R6 if gen1 else None,
                   "runs": [{"at": r, "ok": True} for r in (R4, R5, R6)] if gen1 else []})
    return {"n": 16, "pref": "v", "sh": sh}
