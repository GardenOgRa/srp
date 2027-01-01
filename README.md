# SRP Polska — strona dystrybutora

Polska wersja serwisu wzorowana na strukturze i stylu srp.se (Svenska Räddningsprodukter AB),
przygotowana pod wprowadzenie produktów SRP na rynek polski.

## Struktura

- `index.html` — strona główna (hero, pasek zaufania, kategorie, katalog, branże, proces zakupu B2B, FAQ, newsletter)
- `produkty/index.html` — katalog + 13 podstron kategorii produktów (specyfikacje na bazie danych producenta, dane strukturalne schema.org)
- `dla-kogo.html` — ścieżki branżowe (straż, wojsko, medycyna, WOPR, przemysł, edukacja) z rekomendacjami produktów
- `porownanie-manekinow.html` — tabela porównawcza 6 modeli manekinów
- `zamowienia-publiczne.html` — wsparcie przetargów (OPZ, certyfikaty, kryteria)
- `do-pobrania.html` — karty katalogowe i certyfikaty (placeholdery na PDF-y)
- `filmy.html` — filmy producenta; lista w `data/tresci/strony/filmy.json`, pliki w `img/filmy/` (720p, H.264, z okładką .jpg)
- `faq.html` — pytania i odpowiedzi B2B (ze schema FAQPage)
- `wiedza/` — strefa wiedzy: 3 poradniki startowe (dobór manekina, scenariusze ćwiczeń, kontrola krwotoków)
- `szkolenia.html`, `warunki-zakupu.html`, `zapytanie-ofertowe.html` (rozbudowany formularz RFQ: wiele produktów, przetarg, leasing, pokaz), `o-nas.html`, `aktualnosci.html`, `kontakt.html`
- `sitemap.xml`, `robots.txt` — podmień domenę w `write_seo_files()` w `build.py`
- `css/style.css` — wspólne style (ciemna nawigacja, żółte akcenty, pochyłe nagłówki — jak w oryginale)
- `build.py` — generator (układ stron). Teksty są w `data/`, nie w kodzie.
- `data/tresci/` — treści: produkty, artykuły, aktualności, listy i teksty stron. `data/cennik.json` — ceny brutto (netto liczy build).
- `panel/` — panel edycji (Sveltia CMS 5.7.6, licencja MIT); pola opisuje `panel/config.yml`.

## Panel edycji treści: srp-polska.pl/panel/

Logowanie (raz na przeglądarkę): „Zaloguj się za pomocą tokenu dostępu”, link w okienku otwiera GitHuba.
Token: właściciel zasobu `GardenOgRa`, tylko repozytorium `srp`, uprawnienie Contents — Read and write, z datą ważności.
Tokenu nikomu nie wysyłać; wkleja się go wyłącznie w panelu.

„Zapisz” = zmiana w gałęzi `main` = publikacja po ok. minucie. Każdą zmianę można cofnąć w historii repozytorium.
Gdy plik z treścią jest uszkodzony, budowanie się zatrzymuje i na żywo zostaje poprzednia wersja.

W tekstach działa `**pogrubienie**`, `[link](/kontakt.html)` oraz znaczniki `{telefon}`, `{email}`, `{marka}`, `{firma}`.
Poza panelem zostają: nowe produkty (wymagają zdjęć), główne zdjęcia produktów, polityka prywatności i układ stron.

## Ochrona formularzy przed spamem

Ustawienia: `data/site.json` → `formularze.captcha`. Pusty `site_key` = ochrona wyłączona.
Sam widżet nie wystarcza, bo boty piszą prosto na webhook — token musi sprawdzać n8n. Klucz tajny tylko w n8n, nigdy w repozytorium.

## Serie i zdjęcia w jednym rozmiarze

- Seria i hasła na karcie produktu: plik produktu w `data/tresci/produkty/`. Nowy produkt = nowy plik (nazwa pliku to adres strony) i zdjęcie w `data/zdjecia.json`.
- Zdjęcie główne produktu: `data/zdjecia.json`. Po dodaniu lub zmianie zdjęć uruchom `python3 zdjecia.py`
  (wymaga Pillow) i dodaj `img/card/` oraz `img/tile/` do repozytorium — serwer ich nie generuje.

## Własna domena: srp-polska.pl

Przełączenie jest jednym ruchem, ale **dopiero po ustawieniu DNS** — inaczej strona
przestanie się otwierać.

**Krok 1. Rejestracja w cyber_Folks** — domenę rejestruj na firmę, nie na osobę prywatną.
Przed rejestracją potwierdź mailowo ze Svenska Räddningsprodukter AB prawo do użycia
znaku „SRP" w domenie i ustalcie, co dzieje się z nią przy zakończeniu współpracy.

**Krok 2. DNS w panelu cyber_Folks** — cztery rekordy A dla domeny głównej
(adresy serwerów GitHub Pages) oraz CNAME dla `www`:

```
A     @     185.199.108.153
A     @     185.199.109.153
A     @     185.199.110.153
A     @     185.199.111.153
CNAME www   ogradost.github.io.
```

**Krok 3. GitHub** — Settings → Pages → Custom domain: `srp-polska.pl`, zaznacz
„Enforce HTTPS" (certyfikat wystawia się sam, zwykle w kilkanaście minut).

**Krok 4. Przełącznik w repo** — w `data/site.json` ustaw `"domena": {"aktywna": true}`.
Build sam utworzy plik `CNAME` i przestawi adresy w `sitemap.xml`, `robots.txt`
i w podglądach linków (Open Graph). Zmiana `false` cofa wszystko.

Propagacja DNS trwa od kilkunastu minut do kilku godzin — krok 4 rób po tym, jak
`srp-polska.pl` zacznie się otwierać.

## Podgląd lokalny

```
python3 -m http.server 8123
# → http://localhost:8123
```

## Grafiki i filmy (`img/`)

Katalog `img/` zawiera ok. 190 grafik i 2 filmy mp4 pobrane z www.srp.se skryptem
`scrape_assets.py` (nazwy plików = slug podstrony + numer). Generator (`build.py`)
automatycznie ich używa: największe zdjęcie dla danego produktu trafia jako główne,
reszta (>40 KB, bez miniatur) do galerii, pliki mp4 jako wideo na karcie produktu.
Gdy dla sekcji nie ma pliku, pojawia się placeholder.

**WAŻNE:** to materiały, do których prawa autorskie ma Svenska Räddningsprodukter AB.
Przed publikacją strony potwierdź pisemnie (mail wystarczy) prawo do ich wykorzystania —
to standardowy element umowy o wyłącznej dystrybucji. Najlepiej poproś SRP o oryginalną
paczkę zdjęć w pełnej rozdzielczości i logo w wektorze — wersje ze strony są skompresowane.

**Filmy są bardzo duże** (96 MB i 64 MB) — przed wrzuceniem na serwer skompresuj:

```
brew install ffmpeg
ffmpeg -i img/manekin-pro-elite-02.mp4 -vcodec libx264 -crf 28 -preset slow -vf scale=1280:-2 -acodec aac -b:a 96k img/manekin-pro-elite-02-web.mp4
```

(analogicznie dla drugiego pliku; potem podmień nazwy albo nadpisz oryginały).

## Do uzupełnienia przed startem

1. **Dane firmy** — nazwa, adres, NIP, telefon, e-maile (stałe `BRAND`, `DISTRIBUTOR`, `PHONE`, `EMAIL` w `build.py`).
2. **Zgoda producenta** — potwierdź pisemnie z SRP prawo do używania logo, zdjęć, filmów i treści
   marketingowych na polskiej stronie (standardowy element umowy dystrybucyjnej).
4. **Formularze** — kontakt i zapytanie ofertowe trzeba podpiąć pod backend/skrzynkę
   (np. Formspree, własny endpoint albo wtyczka przy przenosinach na WordPress).
5. **Warunki zakupu** — szkic dostosowany do rynku PL; wymaga weryfikacji prawnej
   (prawo konsumenckie, RODO, polityka prywatności i cookies).
6. **Domena i hosting** — pliki są statyczne, wgrasz je na dowolny hosting.

## Prowadzenie projektu

[Zasady, sesje i punkt wejścia](../prowadzenie-projektow/SRP/README.md).
