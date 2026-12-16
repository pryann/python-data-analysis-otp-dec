# CSV – gyakorló feladatok

A megoldásokat külön fájlba írd (pl. `csv/feladat_1.py`), és a projekt gyökeréből futtasd: `python csv/feladat_1.py`. A `./files/...` elérési utak a gyökérhez képest értendők.

## 1. Átlagfizetés nemenként

**Leckék:** `05_dict_from_csv.py`, `07_statistic.py`

Olvasd be a `files/employees-with-header.csv` fájlt a generátoros `csv_to_dict` függvénnyel. Számold ki nemenként (`gender`) az átlagos éves fizetést (`yearly_salary`), és írd ki nem szerint ABC-sorrendben, egész számra kerekítve:

```
Agender: 135574
Bigender: 106527
...
```

- A CSV-ből minden érték szövegként jön, a fizetést számmá kell alakítani.
- Egy szótárban gyűjtsd nemenként az összeget és a darabszámot, és az átlagot csak a végén számold ki. A teljes fájlt ne töltsd be egy listába.

**Ellenőrzés:** `Female: 119582`, `Male: 117243`

## 2. Szenior munkatársak kigyűjtése új fájlba

**Leckék:** `06_required_columns.py`, `09_dict_list_to_csv.py`

Gyűjtsd ki azokat a munkatársakat, akiknek **10 évnél több** tapasztalatuk van (`years_of_experience`), és a fizetésük **150 000 fölött** van. Az eredményt írd a `files/senior_employees.csv` fájlba, csak ezekkel az oszlopokkal: `id`, `first_name`, `last_name`, `yearly_salary`.

- A beolvasáshoz a `validate_columns`-os megoldást használd, hogy hiányzó oszlop esetén értelmes hibaüzenetet kapj.
- Az írásnál ne felejtsd el a `newline=""` paramétert. Próbáld ki nélküle is Windowson, és nézd meg, mi történik.
- A kimenetben a fizetés szerint csökkenő sorrend legyen (`sorted(..., key=..., reverse=True)`).

**Ellenőrzés:** a fájlban 230 adatsor és egy fejléc van.

## 3. Webshop-rendelések státuszonként

**Leckék:** `04_use_generators.py`, `07_statistic.py`

A `files/webshop_orders.csv` 43 525 rendelési tételt tartalmaz. Generátorral, soronként feldolgozva számold ki rendelési státuszonként (`order_status`):

- a tételek számát,
- az `item_total` összegét két tizedesre kerekítve.

Keresd meg a legnagyobb értékű tételt is (`order_id` és `item_total`).

```
cancelled   8593 db   2298700.13
completed   8733 db   2419712.58
...
Legnagyobb tétel: O00005889 (7014.39)
```

**Bónusz:** a függvény kapja paraméterként a csoportosító és az összegzendő oszlop nevét, így bármelyik CSV-re használható.
