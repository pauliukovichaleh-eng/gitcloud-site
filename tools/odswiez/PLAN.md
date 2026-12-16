# Plan prowadzenia strony (aktualizowany co noc)

Ostatnia noc: 2026-12-15 (panel bez przenagrania: blok „Rozbiory” rozwijany niżej kadru /agenty, adres głów
niewidoczny; dziennik 3 wpisy: wynik nocy jedną linią, panel z powrotem w limitach czasu i wagi, CI przy awarii
wyboru testów puszcza pełny zestaw)

## Nieaktualne
- Panel (nagrać razem, `faketime '<data> 13:35'`, `DARK`, bez pogody, port 18933): główna od 02-07.12 (Odporność,
  wątroba i tarcza, „Organizm”), Infra z przyciskami, Ustawienia jedną stroną, od 10.12 zakładka „Prawa”; panel.mp4
  (`rolik_panel.py`) z widżetem Claude sprzed 28.11, okładki i agenci.mp4 z wersalikami sprzed 20.11. Fake-dane:
  fake_dec.py / fake_sec.py. Grupa „panel” w host/site-refresh nie patrzy na gitcloud-core (static, gate): dopisać.
- Tarcza (/bezopasnost): od 22-24.11 jedna lista „Zdarzenia bezpieczeństwa” i ikony stanu; kadry tarcza-* starsze.
  Przed nagraniem sprawdzić fake_sec.py (potwierdzenia twarzą, klucz Face ID); sekcję płatności ukryć.
- Konsola ISP (public/img/demo): zrzuty z 05.11 w niebieskim motywie „Kolor”; zostają do ciemnego motywu platformy.
- Pulpit: pulpit.mp4 nagrany ręcznie, przepisu brak; od 24.11 „Hasła”, okna plików i druku, od 01.12 kolumna Claude
  z organami, od 09.12 czaty kartami w konsoli i „Pod maską”, od 11.12 okna alertów jak dzwonek. Przenagrać dopiero
  z przepisem (profil demo pulpitu, wymyślone pliki; tryb i światło ukryć).
- Pilot: zrzuty poza PIN mają paletę sprzed 01.12 (różnica 1-3 jednostek jasności, niewidoczna); przy następnej
  widocznej zmianie ekranów przenagrać wszystkie razem.

## Do pokazania
- DNA (strona /dnk, od 06.12): trójwymiarowa spirala modułów rdzenia; kadr na stronę Panelu, gdy `fake.py` poda
  wymyślone zmiany plików rdzenia (zapytanie `genom.SQL_IZM`) i stan kopii na drugim serwerze.
- Organy rdzenia (organ.js, lungs.js, heart.js, liver.js, shield.js): pętla na danych przykładowych na stronę Panelu;
  stoisko `organ-shot` w rdzeniu może być przepisem.
- Panel: zakładka „Ćwiczenia” agentów i tabela ćwiczeń w Infra: kadr na stronę Platforma danych (`final.py … cwiczenia`).
- Głowy: od 26.11 dolne zęby i język przy „n/l”, od 10.12 reakcje w rozmowie (źrenice, odblask, soczewka Tony'ego,
  ramiona, oddech przed odpowiedzią), od 11.12 świecące ucho przy słuchaniu i myśleniu; klipy emocji mają usta
  zamknięte i nie słuchają. Pomysł: klip rozmowy, jeśli head.js da w ?clip stan „słucha”/„mówi” bez dźwięku.
- Jasny motyw: wpis „ten sam agent w dwóch motywach”; kadr pilota w jasnym motywie wymaga pola `thm` (pilot.h)
  w DEMO render.py (dziś motywu nie przełącza).
- Pilot: twarze Tony i Buzz w oknie rozmowy (3.227.2); dodać kadr Buzza.
- Nowy projekt w katalogu: kandydat GitCloud OS (instalator, kreator kont), PL/EN/RU.
- Przy nagraniu panelu: blok szybkości w Infra (od 12.12), licznik „Teraz ważne”, Ctrl+K, okna Issue/PR, filtry.
- Ćwiczenia na maszynie testowej (od 07-08.12): szczepy awarii, nawrót ze źródłem (timer systemd, cron), noc placebo
  bez awarii; wpis techniczny na stronę Agentów lub Platformy danych.
- GitCloud Mesh: kadr ekranu OLED tylko z danymi przykładowymi, bez lokalizacji.

## Nie udało się / ograniczenia
- Noce 13-15.12: grupa „panel” bez kadrów; zmiany w Infra, niżej kadru /agenty i na ekranach niepublicznych.
  Zmiana /bezopasnost 13.12 (kadry i wideo alarmu na stronie) dotyczy prywatnych kamer: do kadrów tarczy brać tylko
  listę zdarzeń z fake_sec.py, bez podglądu alarmu.
- Noc 12.12: głowy nie przenagrane (zmiany szyi Buzza i bliku oka różnią się o 3-5 jednostek, na stronie niewidoczne);
  przy następnej widocznej zmianie głów przenagrać wszystkie, poprawki wejdą razem.
- Pilot: wiersz trybów ze sprawą w toku jeszcze nie występuje w scenariuszu.

## SEO (Marek, obchód 13.12, 60 stron; raport ważny do 21.12)
- Title > 70 znaków tylko na głównej PL/EN/RU (80/85/78): zostaje, to pozycjonowanie właściciela.

## Pomysły
- Pulpit: okno „Samopoczucie” (od 14.12 linie słowami, trójkąty alarmów monitoringu, „napraw pierwsze, będzie N”)
  i wynik nocy w jednej linii: kadr dopiero z przepisem nagrania pulpitu (patrz Nieaktualne).
- Krótki film „noc w GitCloud”: zadania nocne (kopie, przegląd kodu, łatki, dokumentacja) na danych przykładowych.
- Strona Dyżurny admin: grupowanie błędów w logach jako schemat, bez prawdziwych logów (od 11.12 mieszana grupa
  dzieli się na epizody, każdy z własną regułą).
