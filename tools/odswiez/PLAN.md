# Plan prowadzenia strony (aktualizowany co noc)

Ostatnia noc: 2026-12-06 (dziennik: 2 wpisy techniczne, serwer MCP tylko do odczytu i Tony szukający przyczyny;
Panel operacyjny: zdanie o serwerze MCP PL/EN/RU; grupa „panel” bez nagrania: zmiany 05.12 (kalendarz, licznik
trójkątów na ikonie menu, nazwa gościa) nie występują w kadrach strony)

## Nieaktualne
- Panel, strona główna (od 02-04.12): tarcza „Odporność” pierwszym widżetem, pod płucami wątroba i tarcza, alarmy
  awarii tylko w zakładce „Alarmy”, kalendarz „Teraz” w swojej zakładce; Infra: przyciski kopii, usług (biała lista),
  sieci i Proxmox („Kopia”, „Stop”); Ustawienia jedną stroną. Nagrać razem z widżetem Claude, gdy kadr będzie bez
  cyrylicy (niżej); fake-dane wątroby i tarczy sprawdzić w fake_dec.py / fake_sec.py.
- Panel, widżet Claude (panel-decyzje*, panel.mp4): od 28.11-01.12 mózg rycina zamiast świecącej kuli, karty stronami,
  „reakcja / mediana” po prawej, sekcja płatów mózgu z liczbą zdarzeń, pod nim serce i płuca. Nagranie 02.12 (`final.py … decyzje`)
  ma cyrylicę: „готовит карточек”, „реакция”, „обычно отвечаешь”, „к сбросу ~N%”, „доли мозга”, „событий за сутки”,
  nazwy płatów (Датчики, Автоматика, Жизнь, Равновесие). Dopisać zamiany do `PL` w rolik_common.py, sprawdzić, czy
  liczba zdarzeń płatów i serce/płuca biorą dane z `fake_dec.py`, a nie z hosta; dopiero wtedy podmienić kadry.
- Panel: okładki agenci/panel i filmy agenci.mp4, panel.mp4 mają jeszcze nagłówki wersalikami sprzed 20.11 i stare
  etykiety stanu słowami. Przenagrać jak 25.11 kadry modeli: `faketime '<data> 13:35'`, `DARK`, bez pogody.
  Grupa „panel” w tabeli odświeżania nie patrzy na gitcloud-core, choć wygląd panelu zmienia się głównie w rdzeniu;
  dopisać rdzeń (static, gate) do źródeł grupy w host/site-refresh. Na porcie 18932 od 30.11 wisi stary demo-panel
  z innej sesji; noc 02.12 nagrywała na 18933.
- Tarcza (/bezopasnost): od 22-24.11 jedna lista „Zdarzenia bezpieczeństwa” i ikony stanu; kadry tarcza-* starsze.
  Przed nagraniem sprawdzić fake_sec.py (potwierdzenia twarzą, klucz Face ID); sekcję płatności ukryć.
- Konsola ISP (public/img/demo): zrzuty z 05.11 w niebieskim motywie „Kolor”; zostają do ciemnego motywu platformy.
- Pulpit (pulpit-gitcloud): film pulpit.mp4 nagrany ręcznie, przepisu w repo nie ma; od 24-26.11 okno „Hasła”, własne
  okna plików i druku, pomarańczowy Claude, tło stołu, od 01.12 kolumna Claude z mózgiem, sercem i płucami.
  Przenagrać dopiero z przepisem (profil demo pulpitu, wymyślone pliki).
- Pilot: zrzuty poza PIN mają paletę sprzed 01.12 (różnica 1-3 jednostek jasności, niewidoczna); przy następnej
  widocznej zmianie ekranów przenagrać wszystkie razem.

## Do pokazania
- Mózg, serce, płuca, wątroba i tarcza (rdzeń: organ.js, lungs.js, heart.js, liver.js, shield.js): kadr lub krótka pętla organów na danych przykładowych
  na stronę Panelu; stoisko `organ-shot` w rdzeniu może być przepisem.
- Panel: zakładka „Ćwiczenia” agentów i tabela ćwiczeń w Infra: kadr na stronę Platforma danych (`final.py … cwiczenia`).
- Głowy: od 26.11 dolne zęby i język przy „n/l”; klipy emocji mają usta zamknięte. Pomysł: klip mówiącej głowy.
- Jasny motyw: wpis „ten sam agent w dwóch motywach”; pilot ma teraz motywy biały, szary, czarny, grafitowy
  (render.py: sprawdzić, czy symulator przełącza motyw).
- Pilot: twarze Tony i Buzz w oknie rozmowy (3.227.2); dodać kadr Buzza.
- Nowy projekt w katalogu (#1312): kandydat GitCloud OS (instalator, kreator kont), PL/EN/RU.
- Panel: licznik trójkątów „Teraz ważne” na ikonie menu (od 05.12): pokazać przy nagraniu panelu, jeśli fake-dane
  mają sprawę z trójkątem.
- Wyszukiwanie Ctrl+K, okna Issue/PR GitHub, tabele rdzenia z filtrami: kadry przy nagraniu panelu.
- GitCloud Mesh: kadr ekranu OLED tylko z danymi przykładowymi, bez lokalizacji.

## Nie udało się / ograniczenia
- Pilot: wiersz trybów ze sprawą w toku jeszcze nie występuje w scenariuszu.
- Panel: widżet Claude bez nagrania (cyrylica w kadrze, wyżej).

## SEO (Marek, obchód 29.11, nowego obchodu brak)
- Title > 70 znaków tylko na głównej PL/EN/RU (80/85/78): zostaje, to pozycjonowanie właściciela.

## Pomysły
- Krótki film „noc w GitCloud”: zadania nocne (kopie, przegląd kodu, łatki, dokumentacja) na danych przykładowych.
- Strona Dyżurny admin: grupowanie błędów w logach jako schemat, bez prawdziwych logów.
