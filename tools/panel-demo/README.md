# Zrzuty panelu agentów na danych przykładowych

Panel (prywatne repozytorium gitcloud-ai) uruchomiony bez bazy i bez sieci: `run.py` odcina połączenia wychodzące
i podprocesy, zapytania SQL obsługuje `fake.py` (wymyślony dziennik spraw agentów), resztę zwraca pustą.

    cd ~/src/gitcloud-ai && PORT=18932 .venv/bin/python <repo>/tools/panel-demo/run.py &
    python final.py http://my.gitcloud.pl:18932 <katalog>    # Playwright, Chrome z MAP my.gitcloud.pl 127.0.0.1

21.11.2026: dane `fake.py` liczą się od bieżącej godziny, więc w nocy lista „Dziś” wygląda dziwnie; panel uruchamiać
pod `faketime '<data> 13:35:00'` (jak kadry z 18.11). Panel idzie za motywem systemu, a headless Chrome prosi o jasny:
konteksty mają `DARK` (color_scheme dark) z `rolik_common.py`; prawdziwa pogoda w nagłówku (`.gc-wx`) jest w `HIDE_SEL`.

`final.py` tłumaczy kilka brakujących napisów na polski i sprawdza, czy w kadrze nie ma cyrylicy. Wspólne dla zrzutów
i filmów jest w `rolik_common.py`: zamiany napisów `PL`, `HIDE` (bez „Dom (tylko odczyt)”, przycisku mostu i paska
finansów), kontrola cyrylicy `CYR`, kodowanie filmu `koduj`. Warsztaty (`workshop.py`) czytają prawdziwy stan z dysku,
więc `fake.py` je wyłącza.
Obrazy: PNG → WebP (jakość 82) do public/img/projekty/panel-*.webp.

Strona modeli (`/ai-router`): `fake_llm.py` generuje wymyślone wywołania LLM z 30 dni (wymyślone aplikacje agentów,
publiczne nazwy modeli, kwoty i salda przykładowe), wynik jakości modeli i limity; podmienia status bramki LLM,
salda i nocny przegląd kodu. Zrzuty: `python final.py http://my.gitcloud.pl:18932 <katalog> modele`.

Karty decyzji (pulpit Claude na stronie głównej panelu): `fake_dec.py` daje wymyślone pytania agentów do właściciela
z wariantami, dziennik decyzji z wynikami, dwie sesje Claude i limity. Zrzuty samego widżetu:
`python final.py http://my.gitcloud.pl:18932 <katalog> decyzje` (komputer, komputer z rozwiniętymi szczegółami i dziennikiem, telefon).
`JASNY=1` przed `python final.py` robi zrzut dowolnego trybu w jasnym tonie (do postów).

Okładka karty „Panel operacyjny” (16:9): wycinek 1280×720 ze zrzutu `/ai-router` w 2x (`DSF=2 python final.py … modele`),
od punktu (190, 192): saldo poniżej etykiety kategorii karty także na telefonie (karta 2:1 ucina górę). WebP (jakość 82) do `public/img/projekty/panel-okladka.webp`.
20.11.2026: kadr przesunięty o 36 px w dół, górne 152 px wypełnione rozciągniętym wierszem y=152 (bez urwanej zakładki „Modele”),
żeby „SALDO” nie stykało się z etykietą na telefonie; wersja karty 760×428 (`public/img/karta/`) z tego samego obrazu.

Okładka karty „Agenci AI” (16:9, 02.12.2026, #2738): `DSF=2 python final.py http://my.gitcloud.pl:18932 <katalog> okladka`
składa 1280×720: blok «Wg agentów» bez nagłówka, 800 px szerokości na środku, dookoła kolor bloku. Duża karta na komputerze
pokazuje środek ok. 1.27:1 (`object-fit:cover`), więc stary kadr na całą szerokość ucinał legendę. WebP (jakość 82) do
`public/img/projekty/agenci-okladka.webp` i wersja karty 760×428 (jakość 72) do `public/img/karta/`.
07.12.2026 (#3047): ten sam tryb składa też `agenci-okladka-tel` (2:1, 1280×640) dla karty na telefonie: mniejszy
pierścień, klucz powiększony, „→ N” w wierszu imienia (CSS tylko na zrzucie), napisy ok. 1.7 raza większe niż w kadrze 16:9.
WebP (jakość 82) do `public/img/projekty/agenci-okladka-tel.webp`, pole `image_tel` w `projects.json` (`<picture>` w ProjectCard
do 620 px), kopia 760 px przez `node tools/miniatury.mjs`.

Film „Agenci AI” (`/img/projekty/agenci.mp4`, 1280×720, ok. 25 s): `python rolik.py <katalog>` nagrywa przejście
po panelu (przegląd /agenty, szczegóły sprawy, karty Tony, Sally, Buzz) przez CDP screencast (JPEG 92) z narysowanym
kursorem; tłumaczy opisy postaci na polski, ukrywa listę harmonogramu i sprawdza cyrylicę w kadrze w każdym punkcie.
Na końcu `koduj()`: klatki → ffconcat z czasami → H.264 (`-preset veryslow -crf 28 -tune stillimage`) prosto do
`public/img/projekty/agenci.mp4`, plakat `agenci-wideo.jpg` = klatka z 2. sekundy.

Film „Panel operacyjny” (`/img/projekty/panel.mp4`, 1280×720, ok. 33 s): przed nagraniem uruchomić panel od nowa
(odpowiedź zmienia dane `fake_dec.py` do restartu), potem `python rolik_panel.py <katalog>`. Scenariusz: pulpit Claude
na stronie głównej → szczegóły pytania → odpowiedź jednym kliknięciem (chwila na cofnięcie, potem „w trakcie”, karta
przechodzi do dziennika z wymyślonym wynikiem) → dziennik decyzji → zakładka „Modele”, rozwinięty wynik modelu.
Pasek finansów u góry i nazwa użytkownika w nagłówku ukryte (`HIDE`). Kodowanie i plakat `panel-wideo.jpg` jak przy „Agenci AI”.

Strona «Bezpieczeństwo» (`/bezopasnost`, projekt „Tarcza GitCloud”): `fake_sec.py` daje wymyślone listy ochrony serwera
(fail2ban, AIDE, Lynis, kopie, aktualizacje), tarczę wiadomości (liczniki, listy phishingu) i dziennik złapanych wiadomości
(nadawcy w domenach `.example`, numery ukryte); ochrona mieszkania bez zdarzeń i ukryta na zrzucie. Zrzuty:
`DSF=2 python final.py http://my.gitcloud.pl:18932 <katalog> tarcza` (komputer, telefon, wycinek od «Tarcza wiadomości»).
WebP (jakość 82): `tarcza-panel` (1440 px), `tarcza-tel`, `tarcza-listy` (1240 px) i `tarcza-listy-tel`; okładkę 16:9
`tarcza-okladka.png` tryb robi sam (przy `DSF=2`). 19.12.2026: strona to incydenty, kontrole i dziennik; `fake_sec.py` zeruje
kontrole czytające stan prawdziwego serwera (każdą nową w `overview.security_view` trzeba tam dopisać). Potem `node tools/miniatury.mjs`.

Karta strażnika Claude (Face ID, 27.11.2026): panel z `DEMO_GUARD=1` dostaje na górze wymyśloną kartę „Claude prosi: …”
(jak `guard_card.py`: polecenie, folder, „Zezwól” / „Odmów”). Zrzut karty w jasnym tonie:
`python final.py http://my.gitcloud.pl:18932 <katalog> faceid` (komputer i telefon). Ton jasny ustawia localStorage
przeglądarki, a `POST /tone` jest odcięty, bo plik tonu jest wspólny z prawdziwym panelem.

Ćwiczenia „żywe awarie” (Infra › Usługi, 27.11.2026): `fake.py` podmienia `infra.live_drill` na usługi i czasy z prawdziwego
przebiegu 20.11 (bez prywatnej usługi finansów). Zrzut rozwiniętej sekcji w jasnym tonie:
`python final.py http://my.gitcloud.pl:18932 <katalog> uczenia` (komputer i telefon).

27.11.2026: zakładka «Ćwiczenia» agentów (`/agenty`, klucz `e`): `fake.py` podaje prawdziwy plan i dziennik ćwiczeń serwera Sally
bez usługi finansów. Zrzuty: `python final.py http://my.gitcloud.pl:18932 <katalog> cwiczenia` (jasny ton; do posta — wersja telefonu,
na komputerze siatka dwóch kolumn zostawia lukę).

02.12.2026: «Automatyzacja» (`/automatyzacja`): `fake.py` daje 14 wymyślonych zadań systemd (bez finansów i domu), jeden chwilowy
błąd (kod 75) i 10 timerów hosta. Zrzut całej strony w jasnym tonie (post LinkedIn o systemd i LISTEN/NOTIFY):
`python final.py http://my.gitcloud.pl:18932 <katalog> harmonogram` (komputer i telefon; telefon bez działu i czasu trwania, kadr do bloku nieudanych, ok. 4:5 pod lentę LinkedIn).

Film „Tarcza GitCloud” (`/img/projekty/tarcza.mp4`, 1280×720, ok. 37 s): `python rolik_tarcza.py <katalog> [adres panelu]`. Scenariusz
od 19.12.2026: ocena i licznik tarczy → „Czeka na ciebie” z rozwiniętym mailem „dopłata do przesyłki” i czatem „własny kurier” →
kontrole, tarcza wiadomości z listami phishingu → dziennik. 23.11.2026: taśma zbiera też prawdziwe wejścia twarzą (`vhod`) i stan okna/kamery, więc `fake_sec.patch()`
daje je puste i zdrowe; ochrona mieszkania i klucz Face ID ukryte w kadrze. Motyw panelu idzie z wyboru właściciela
na maszynie (`tone.get`), `run.py` go zeruje, żeby `DARK` dawał ciemne kadry. Bez cyrylicy i błędów w kadrze skrypt nie koduje.

02.12.2026, wersje dla telefonu (pole `tel` w galerii): tryby domyślny, `decyzje` i `tarcza` robią też `*-tel.png`;
`odpornosc-uslugi-tel.webp` = `infra-uczenia-tel.png` z trybu `uczenia`. WebP jakość 82 pod tą samą nazwą w public/img/projekty/.

06.12.2026: zakładka «Ćwiczenia» — panel czyta plan i dziennik jednym `infra.ucheniya()`, więc `fake.py` podmienia właśnie je
(bez prywatnych usług: finanse `kill:bank`, światło i ochrona domu `kill:stem`); nowe napisy planu (etap «Sprzątanie», cel 20 min)
— w `PL` (`rolik_common.py`). Karta Tony na telefonie (post LinkedIn): `JASNY=1 python final.py http://my.gitcloud.pl:18932 <katalog> tony`.

07.12.2026: mózg widżetu Claude liczy zdarzenia z dziennika szyny (`bus.tail`), więc `fake_dec.py` podaje wymyślone zdarzenia
z doby (po temacie na płat, `BUS`) i wyłącza zapis dobowego podsumowania płatów (`mozg.sutki`) do pliku stanu prawdziwego panelu.

08.12.2026: tabele szczepów ćwiczeń «Choroby» i «Wirusy tarczy» (`/agenty`, zakładka «Ćwiczenia»): `fake_szczepy.py` daje stan
szczepów z 08.12 po polsku (bez plików serwera i wzorów prawdziwych listów). Zrzut telefonu w jasnym tonie (post LinkedIn o szczepach i
mutacjach): `python final.py http://my.gitcloud.pl:18932 <katalog> szczepy` — wirusy na stronie 2 (v6 i pokonane mutanty), choroby na stronie 1.

16.12.2026, okładki EN/RU: `JEZYK=en` albo `JEZYK=ru` przed `DSF=2 python final.py … okladka` i `… modele` (ten drugi
robi też `panel-okladka.png`). Pliki `*-okladka*-en.webp` / `-ru.webp`, pola `image` i `image_tel` w `projects.i18n.json`,
potem `node tools/miniatury.mjs`.

Kadry na telefon (`image_tel`, 2:1; WebP 82, potem `node tools/miniatury.mjs`) nie są wycinkami okładek 16:9, tylko osobnymi
zrzutami (21.12.2026): `panel-okladka-tel{,-en,-ru}` = jedna karta decyzji, `JEZYK=pl|en|ru python final.py
http://my.gitcloud.pl:18932 <katalog> karta`; `isp-okladka-tel` = `python ../isp/shoot.py dashboard=/ <katalog> karta`.

24.12.2026: zrzuty telefonu zawsze bez dolnego paska (`#gc-tabbar`): pokazuje działy prywatne. `fake.py` rozpoznaje zapytanie
o dobę agentów także z `WITH` na początku (bez tego pierścień pokazuje 0 działań).

26.12.2026: rdzeń zmniejsza skrypty przez `esbuild`, więc `run.py` przepuszcza ten jeden podproces (reszta nadal odcięta);
bez niego `/static/*.js` odpowiadały 500, a zrzuty wychodziły bez paska stanu i z pustymi listami.

30.12.2026: `HIDE_SEL` ukrywa też ikonę działu prywatnego w bocznym menu (zrzuty na komputerze).
