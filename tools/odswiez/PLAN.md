# Plan prowadzenia strony (aktualizowany co noc)

Ostatnia noc: 2026-12-19 (Tarcza przenagrana: 4 kadry, okładka i film ze strony z incydentami; głowy bez zmian, spojrzenie
przy westchnieniu widać tylko w rozmowie; dziennik 3 wpisy: centrum bezpieczeństwa, tydzień Claude, kopia bazy w całości)

## Nieaktualne
- Panel (nagrać razem, `faketime '<data> 13:35'`, `DARK`, bez pogody, port 18933): główna od 02-07.12 (Odporność,
  wątroba i tarcza, „Organizm”), Infra z przyciskami, Ustawienia jedną stroną, od 10.12 zakładka „Prawa”; panel.mp4
  (`rolik_panel.py`) z widżetem Claude sprzed 28.11, okładki i agenci.mp4 z wersalikami sprzed 20.11. Fake-dane:
  fake_dec.py / fake_sec.py. Grupa „panel” w host/site-refresh nie patrzy na gitcloud-core (static, gate): dopisać.
- Karty decyzji (panel-decyzje*, panel.mp4): od 18.12 wszystkie pytania na jednej stronie, dziennik decyzji przeszedł do
  bloku „Do rozpatrzenia” (razbor) niżej. Demo go już pokazuje (fake_dec.py), ale kadr „szczegóły” i rolik_panel.py szukają
  dziennika w widżecie; paski limitów w demo rysują się prawie puste, sprawdzić przed nagraniem.
- Konsola ISP (public/img/demo): zrzuty z 05.11 w niebieskim motywie „Kolor”; zostają do ciemnego motywu platformy.
- Pulpit: pulpit.mp4 nagrany ręcznie, przepisu brak; od 24.11 „Hasła”, okna plików i druku, od 01.12 kolumna Claude
  z organami, od 09.12 czaty kartami w konsoli i „Pod maską”, od 11.12 okna alertów jak dzwonek. Przenagrać dopiero
  z przepisem (profil demo pulpitu, wymyślone pliki; tryb i światło ukryć).
- Pilot: zrzuty poza PIN mają paletę sprzed 01.12 (różnica 1-3 jednostek jasności, niewidoczna); przy następnej
  widocznej zmianie ekranów przenagrać wszystkie razem.

## Do pokazania
- Główna panelu: „Tydzień Claude” (od 18.12) i „Samopoczucie” z sercem w stylu ryciny (od 17.12): kadr dopiero, gdy
  napisy widżetu tygodnia będą po polsku, a stan organów w demo wymyślony (dziś czyta prawdziwy serwer).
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
- Ćwiczenia na maszynie testowej (od 07-08.12): szczepy awarii, nawrót ze źródłem (timer systemd, cron), noc placebo
  bez awarii; wpis techniczny na stronę Agentów lub Platformy danych.

## Nie udało się / ograniczenia
- Głowy: drobne zmiany z 12.12 (szyja Buzza, blik oka) niewidoczne na stronie; wejdą przy następnym pełnym nagraniu.

## SEO (Marek, obchód 13.12, 60 stron; raport ważny do 21.12)
- Nic otwartego: title głównej PL/EN/RU skrócony do 70 znaków 16.12, następny obchód to potwierdzi.

## Pomysły
- Pulpit: okno „Samopoczucie” (od 14.12 linie słowami, trójkąty alarmów monitoringu, „napraw pierwsze, będzie N”)
  i wynik nocy w jednej linii: kadr dopiero z przepisem nagrania pulpitu (patrz Nieaktualne).
- Krótki film „noc w GitCloud”: zadania nocne (kopie, przegląd kodu, łatki, dokumentacja) na danych przykładowych.
