# Plan prowadzenia strony (aktualizowany co noc)

Ostatnia noc: 2026-12-11 (głowy przenagrane: włosy Sally, nos i powieki Tony'ego, ciemny i jasny ton, filmy;
dziennik 3 wpisy: włosy z przed/po, głowy reagują na rozmowę, uprawnienia agentów; opis Agentów AI o reakcjach głów;
wyjscie.py nie pisze już nieużywanych plakatów glowa-tony/glowa-buzz)

## Nieaktualne
- Panel (nagrać razem, `faketime '<data> 13:35'`, `DARK`, bez pogody, port 18933, bo 18932 zajęty od 30.11): główna
  od 02-07.12 (Odporność pierwsza, wątroba i tarcza, DNA pod wątrobą zawsze, „Organizm” zamiast DNA/hormonów/
  mikrobiomu, samopoczucie w tarczy), Infra z przyciskami, Ustawienia jedną stroną, od 10.12 zakładka „Prawa”
  obok „Agenci · Modele” (tabela zgód agentów; sama jedna etykieta nie uzasadnia osobnego nagrania); film panel.mp4 (widżet Claude
  sprzed 28.11, `rolik_panel.py`), okładki i agenci.mp4 z nagłówkami wersalikami sprzed 20.11. Fake-dane wątroby
  i tarczy sprawdzić w fake_dec.py / fake_sec.py. Grupa „panel” w host/site-refresh nie patrzy na gitcloud-core
  (static, gate), choć wygląd panelu zmienia się głównie tam: dopisać do źródeł grupy.
- Tarcza (/bezopasnost): od 22-24.11 jedna lista „Zdarzenia bezpieczeństwa” i ikony stanu; kadry tarcza-* starsze.
  Przed nagraniem sprawdzić fake_sec.py (potwierdzenia twarzą, klucz Face ID); sekcję płatności ukryć.
- Konsola ISP (public/img/demo): zrzuty z 05.11 w niebieskim motywie „Kolor”; zostają do ciemnego motywu platformy.
- Pulpit (pulpit-gitcloud): film pulpit.mp4 nagrany ręcznie, przepisu w repo nie ma; od 24-26.11 okno „Hasła”, własne
  okna plików i druku, pomarańczowy Claude, tło stołu, od 01.12 kolumna Claude z mózgiem, sercem i płucami, od 08.12
  czaty Claude Code w oknie konsoli, od 09.12 kartami w jednym rzędzie z grupami projektów, a w kolumnie widżetów
  „Pod maską” (sprzęt z wykresami, procesy, maszyny; tryb i światło przy nagraniu ukryć).
  Przenagrać dopiero z przepisem (profil demo pulpitu, wymyślone pliki).
- Pilot: zrzuty poza PIN mają paletę sprzed 01.12 (różnica 1-3 jednostek jasności, niewidoczna); przy następnej
  widocznej zmianie ekranów przenagrać wszystkie razem.

## Do pokazania
- DNA (strona /dnk, od 06.12): trójwymiarowa spirala modułów rdzenia; kadr na stronę Panelu, gdy `fake.py` poda
  wymyślone zmiany plików rdzenia (zapytanie `genom.SQL_IZM`) i stan kopii na drugim serwerze.
- Mózg, serce, płuca, wątroba i tarcza (rdzeń: organ.js, lungs.js, heart.js, liver.js, shield.js): kadr lub krótka pętla organów na danych przykładowych
  na stronę Panelu; stoisko `organ-shot` w rdzeniu może być przepisem.
- Panel: zakładka „Ćwiczenia” agentów i tabela ćwiczeń w Infra: kadr na stronę Platforma danych (`final.py … cwiczenia`).
- Głowy: od 26.11 dolne zęby i język przy „n/l”, od 10.12 reakcje w rozmowie (źrenice, odblask, soczewka Tony'ego,
  ramiona, oddech przed odpowiedzią); klipy emocji mają usta zamknięte i nie słuchają. Pomysł: klip rozmowy, jeśli
  head.js da w ?clip stan „słucha”/„mówi” bez dźwięku.
- Jasny motyw: wpis „ten sam agent w dwóch motywach”; pilot ma motywy biały, szary, czarny, grafitowy. render.py
  motywu nie przełącza (sprawdzone 09.12): motyw ustawia pole `thm` wiadomości przywracania ustawień (pilot.h),
  dodać ją do DEMO w render.py dla kadru w jasnym motywie.
- Pilot: twarze Tony i Buzz w oknie rozmowy (3.227.2); dodać kadr Buzza.
- Nowy projekt w katalogu (#1312): kandydat GitCloud OS (instalator, kreator kont), PL/EN/RU.
- Panel: licznik trójkątów „Teraz ważne” na ikonie menu (od 05.12): pokazać przy nagraniu panelu, jeśli fake-dane
  mają sprawę z trójkątem.
- Wyszukiwanie Ctrl+K, okna Issue/PR GitHub, tabele rdzenia z filtrami: kadry przy nagraniu panelu.
- Ćwiczenia na maszynie testowej (od 07-08.12): szczepy awarii, nawrót ze źródłem (timer systemd, cron), noc placebo
  bez awarii; wpis techniczny na stronę Agentów lub Platformy danych.
- GitCloud Mesh: kadr ekranu OLED tylko z danymi przykładowymi, bez lokalizacji.

## Nie udało się / ograniczenia
- Noc 11.12: panel bez nowych kadrów (jedyna widoczna zmiana to etykieta zakładki „Prawa”, wyżej).
- Pilot: wiersz trybów ze sprawą w toku jeszcze nie występuje w scenariuszu.

## SEO (Marek, obchód 06.12; nowego obchodu brak)
- Title > 70 znaków tylko na głównej PL/EN/RU (80/85/78): zostaje, to pozycjonowanie właściciela.

## Pomysły
- Krótki film „noc w GitCloud”: zadania nocne (kopie, przegląd kodu, łatki, dokumentacja) na danych przykładowych.
- Strona Dyżurny admin: grupowanie błędów w logach jako schemat, bez prawdziwych logów.
