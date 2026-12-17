# Pandas – gyakorló feladatok (01–02)

A megoldásokat egy új notebookba írd a `pandas` mappában (pl. `pandas/feladatok_01-02.ipynb`). Így a `../files/...` elérési utak ugyanúgy működnek, mint a leckékben.

## 1. Beolvasás CSV-ből

**Leckék:** `01_read.ipynb`

Olvasd be a `../files/webshop_orders.csv` fájlt úgy, hogy:

- csak az `order_id`, `order_date`, `quantity` és `item_total` oszlop kerüljön be (`usecols`),
- az `order_date` dátum típusú legyen (`parse_dates`).

Utána nézd meg a tábla méretét (`shape`), az oszlopok típusát (`dtypes`) és a statisztikai összefoglalót (`describe`). A kimenet alapján válaszolj:

- Melyik nap volt az első és az utolsó rendelés?
- Legfeljebb hány darabot rendeltek egy tételből?
- Mekkora a legnagyobb tételösszeg?

**Ellenőrzés:** a tábla mérete `(43525, 4)`, az `order_date` típusa `datetime64`. Az első rendelés 2024-01-01-én, az utolsó 2025-11-14-én volt. A legnagyobb mennyiség 3, a legnagyobb tételösszeg 7014.39.

**Tipp:** próbáld ki `parse_dates` nélkül is. Ilyenkor az `order_date` szöveg marad, és a `describe` nem számol vele.

## 2. Szűrés több feltétellel

**Leckék:** `01_read.ipynb`, `02_filter.ipynb`

Olvasd be a `../files/webshop.xlsx` fájl `orders` munkalapját, és számold meg `len`-nel:

1. Hány `processing` állapotú tétel van, amelyből 3 darabot rendeltek?
2. Hány tétel `shipped` **vagy** `completed` állapotú, és ezen belül kisebb az ára (item_price) 100-nál? Használd az `isin`-t.
3. Hány tétel összege nagyobb 2000-nél, **vagy** hány tételből rendeltek 3 darabot?
4. Hány lemondott (`cancelled`) tétel összege volt 2000 felett?

**Ellenőrzés:** 836, 661, 4629, 119.

**Tipp:** minden feltételt tegyél zárójelbe. Az `&` és a `|` erősebben köt, mint a `==` és a `>`, ezért zárójel nélkül hibát kapsz.

## 3. Egy hónap érvényes rendelései

**Leckék:** `02_filter.ipynb`

Az `orders` munkalapból válogasd ki a **2024 decemberi** tételeket. Hagyd ki közülük a lemondott és a visszaküldött tételeket (`~` és `isin`).

1. Hány decemberi tétel van összesen, és hány marad a kizárás után?
2. Hogyan oszlanak meg a megmaradt tételek állapot szerint (`value_counts`)?
3. Ellenőrizd `agg(["min", "max"])`-szel, hogy a dátumok tényleg decemberbe esnek.

**Ellenőrzés:** 1972 decemberi tétel van, a kizárás után 1231 marad. Ebből `processing` 454, `shipped` 411, `completed` 366. A legkorábbi dátum 2024-12-01, a legkésőbbi 2024-12-31.

**Tipp:** a hónap végét a következő hónap első napjával zárd le: `>= "2024-12-01"` és `< "2025-01-01"`. Ha `<= "2024-12-31"`-et írsz, a 31-i rendelések kimaradnak (1897 tétel jön ki 1972 helyett). Ennek oka, hogy a 31-i rendelések időpontja nagyobb, mint `2024-12-31 00:00:00`.
