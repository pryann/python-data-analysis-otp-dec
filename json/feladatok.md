# JSON – gyakorló feladatok

A megoldásokat külön fájlba írd (pl. `json/feladat_1.py`), és a projekt gyökeréből futtasd: `python json/feladat_1.py`.

## 1. CSV átalakítása JSON-ná

**Leckék:** `03_write_json_file.py`, `csv/05_dict_from_csv.py`

Alakítsd át a `files/employees-with-header.csv` fájlt a `files/employees_converted.json` fájllá: egy lista legyen benne, minden munkatárs egy objektum.

- Az `id`, `yearly_salary` és `years_of_experience` mező **szám** legyen a JSON-ban, ne szöveg (`"id": 1`, nem `"id": "1"`).


## 2. Toplista és tapasztalati sávok

**Leckék:** `05_statistics.py`

A `files/employees.json` alapján:

1. Írd ki az 5 legjobban kereső munkatárs nevét és fizetését, csökkenő sorrendben (`sorted` + `key=lambda ...`, majd szeletelés).

