# Plan prowadzenia strony (aktualizowany co noc)

Ostatnia noc: 2026-12-30 (nowe zrzuty agentów, Tony'ego i Sally na komputerze: węższe menu, ciepły grafit, bez ikony
działu prywatnego; w głowach zmieniły się tylko warstwy CSS, bez nagrania; dziennik 3 wpisy: karta agenta, panel wysyła
tylko zmiany, liczby ze źródła w teście głosu)

## Nieaktualne
- Panel (nagrać razem, `faketime '<data> 13:35'`, `DARK`, bez pogody, port 18933): główna od 02-07.12 (Odporność,
  wątroba i tarcza, „Organizm”), Infra z przyciskami, Ustawienia jedną stroną, od 10.12 zakładka „Prawa”; panel.mp4
  (`rolik_panel.py`) z widżetem Claude sprzed 28.11, okładki i agenci.mp4 z wersalikami sprzed 20.11. Fake-dane:
  fake_dec.py / fake_sec.py. Grupa „panel” w host/site-refresh nie patrzy na gitcloud-core (static, gate): dopisać.
- Panel, reszta zrzutów: demo działa (26.12), ale nie podmieniłem. Modele: wykresy są teraz w odcieniach szarości i serie
  trudno odróżnić, najpierw kolory serii w rdzeniu; stary kadr telefonu ma jeszcze dolny pasek.
  Zrzut telefonu z listą agentów różni się tylko odcieniem.
- Od 24.12 szarości panelu, pilota i tej strony są cieplejsze; zrzuty panelu w chłodnej wymieniać przy okazji nagrań.
- Karty decyzji (panel-decyzje*, panel.mp4): od 18.12 wszystkie pytania na jednej stronie, dziennik decyzji przeszedł do
  bloku „Do rozpatrzenia” (razbor) niżej. Demo go już pokazuje (fake_dec.py), ale kadr „szczegóły” i rolik_panel.py szukają
  dziennika w widżecie; paski limitów w demo rysują się prawie puste, sprawdzić przed nagraniem.
- Konsola ISP (public/img/demo): zrzuty z 05.11 w niebieskim motywie „Kolor”; zostają do ciemnego motywu platformy.
- Pulpit: pulpit.mp4 nagrany ręcznie, przepisu brak; od 24.11 „Hasła”, okna plików i druku, od 01.12 kolumna Claude
  z organami, od 09.12 czaty kartami w konsoli i „Pod maską”, od 11.12 okna alertów jak dzwonek. Przenagrać dopiero
  z przepisem (profil demo pulpitu, wymyślone pliki; tryb i światło ukryć).

## Do pokazania
- CI pilnuje samych testów (od 29.12): scalenie nie przejdzie, gdy z kontroli znika krok, kod błędu jest połykany albo
  rośnie lista wyjątków; wpis techniczny na stronę Rdzenia.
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
- Panel: Ustawienia, „Noc” (od 20.12): lista nocnych zadań z trzema stanami; kadr razem z nagraniem Ustawień, wymyślone
  zadania w `fake.py`.
- Motyw „ocean” (od 23.12: panel, pulpit, pilot i przełącznik na tej stronie) i ciemniejszy, neutralny grafit: wpis
  z kadrem strony w obu motywach; kadry pilota są w motywie podstawowym, więc ich nie pokazują.
- Pilot: kadr Buzza w oknie rozmowy dopiero, gdy firmware podpisze go BUZZ (`WHO_NAME` w voice.h ma jeszcze starą nazwę).
- Baza danych: nocne zadanie przebudowuje rozdęte indeksy PostgreSQL samo, a całą tabelę (VACUUM FULL) tylko za zgodą
  właściciela (od 26.12): wpis z liczbami przed i po, gdy pierwszy przebieg się potwierdzi.
- Nowy projekt w katalogu: kandydat GitCloud OS (instalator, kreator kont), PL/EN/RU.
- Ćwiczenia na maszynie testowej (od 07-08.12): szczepy awarii, nawrót ze źródłem (timer systemd, cron), noc placebo
  bez awarii; wpis techniczny na stronę Agentów lub Platformy danych.

## Nie udało się / ograniczenia
- Głowy: drobne zmiany z 12.12 (szyja Buzza, blik oka) niewidoczne na stronie; wejdą przy następnym pełnym nagraniu.

## SEO (Marek, obchód 27.12, 66 stron)
- Nic otwartego, zero uwag.

## Pomysły
- Pulpit: okno „Samopoczucie” (od 14.12 linie słowami, trójkąty alarmów monitoringu, „napraw pierwsze, będzie N”)
  i wynik nocy w jednej linii: kadr dopiero z przepisem nagrania pulpitu (patrz Nieaktualne).
- Krótki film „noc w GitCloud”: zadania nocne (kopie, przegląd kodu, łatki, dokumentacja) na danych przykładowych.
