
## 4. Hány nyelven dolgozik egy fejlesztő? – oszlopdiagram

**Leckék:** `03_data_analysis.py`

A `03_data_analysis.py` azt számolta meg, melyik nyelvet hányan használják. Most ugyanabból a fájlból (`files/survey_light.csv`) azt derítsd ki, hogy egy válaszadó **hány nyelvet** jelölt meg, és ezt ábrázold oszlopdiagramon: X tengely a nyelvek száma (1, 2, 3, …), Y tengely a válaszadók száma.

1. Olvasd be a fájlt pandasszal, az üres válaszokat hagyd ki (`dropna()`).
2. Egy `Counter`-rel számold meg, hány válaszadó jelölt meg 1, 2, 3, … nyelvet. Egy válasz nyelveinek száma: `len(response.split(";"))`.
3. Rendezd a párokat a nyelvek száma szerint növekvő sorrendbe (`sorted(counter.items())`), majd bontsd két listára a `zip(*...)` trükkel, ahogy a leckében.
4. Rajzold ki függőleges oszlopdiagramként (`plt.bar`). Az X tengelyen minden érték kapjon feliratot: `plt.xticks(numbers)`.
5. A megoldást két függvénybe szervezd, ahogy a leckében: az egyik számol, a másik rajzol. Mentés: `survey_language_count.svg`.

**Kérdések:** hány nyelv a leggyakoribb? Mi lehet a magyarázata a diagram jobb szélén látható kis kiugrásnak?

**Bónusz:**

- Az Y tengelyen darabszám helyett százalék legyen (darabszám / összes válaszadó × 100).
- Jelöld az átlagos nyelvszámot egy függőleges szaggatott vonallal: `plt.axvline(mean, color="red", linestyle="--", label=...)`, jelmagyarázattal.
