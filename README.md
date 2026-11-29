[README.md](https://github.com/user-attachments/files/35572824/README.md)
# SZMG IT hibajegykezelő – Python projektfeladat

## Hallgató
Név: [Szabó-Märtz Gabriella ESGASC]

Monogram: SZMG

Tantárgy: Szkript nyelvek Python

Intézmény: Dunaújvárosi Egyetem

## Feladat leírása
A projekt egy grafikus felületű IT hibajegykezelő alkalmazás. Segítségével informatikai problémák rögzíthetők, megtekinthetők, kereshetők, módosíthatók és törölhetők. A program a hibajegyeket CSV-fájlban tárolja, így az adatok a program bezárása után is megmaradnak.

## Indítás
A projekt futtatásához Python 3 szükséges. A Tkinter a legtöbb Python-telepítés része.

1. Csomagold ki a projekt mappáját.
2. Nyiss terminált a projekt mappájában.
3. Futtasd a következő parancsot:

```bash
python main.py
```

A program első indításkor automatikusan létrehozza a `hibajegyek.csv` fájlt az első mentéskor.

## Modulok és függvények

### Tanult modul: tkinter
A grafikus felület és az eseménykezelés megvalósítására szolgál.

Felhasznált elemek:
- `tk.Tk()`
- `ttk.Frame()`
- `ttk.Label()`
- `ttk.Entry()`
- `ttk.Button()`
- `ttk.Treeview()`
- `mainloop()`

### Bemutatandó modul: csv
A fájlalapú adattárolást valósítja meg.

Felhasznált elemek:
- `csv.DictReader()` – a CSV-fájl sorainak szótárként történő beolvasása.
- `csv.DictWriter()` – szótárak CSV-fájlba írása.
- `writeheader()` – az oszlopnevek kiírása.
- `writerows()` – több hibajegy egyidejű kiírása.

### Saját modul: szmg_modul.py
A saját modul neve tartalmazza a hallgató monogramját.

Saját függvények:
- `szmg_validal_hibajegy(cim, leiras)` – ellenőrzi a hibajegy kötelező adatait.
- `szmg_kovetkezo_azonosito(hibajegyek)` – előállítja a következő hibajegy-azonosítót.

Saját osztály:
- `SZMGHibajegy` – egy hibajegy adatait tárolja, és azokat szótár formájában adja vissza az `adatsor()` metódussal.

## Programfunkciók
- Új hibajegy létrehozása.
- Hibajegyek listázása.
- Keresés a hibajegyek adatai között.
- Kijelölt hibajegy módosítása.
- Kijelölt hibajegy törlése.
- Hibajegyek mentése és visszatöltése CSV-fájlból.
- Űrlap ürítése.

## Eseménykezelés
- A gombok `command` paramétere kezeli a kattintásokat.
- A keresőmező `<KeyRelease>` eseménye gépelés közben frissíti a találatokat.
- A táblázat `<<TreeviewSelect>>` eseménye betölti a kijelölt hibajegy adatait az űrlapra.

## Osztályok
- `HibajegyKezeloApp` – a grafikus alkalmazás működését kezeli.
- `SZMGHibajegy` – egy hibajegy adatmodellje.

## Projektfájlok
- `main.py` – a program indítása és a grafikus felület.
- `szmg_modul.py` – saját modul, függvények és osztály.
- `hibajegyek.csv` – a hibajegyek adatfájlja, automatikusan létrejön.
- `README.md` – dokumentáció.

## GitHub
Hozz létre egy új GitHub repository-t `IT-Hibajegykezelo-SZMG` néven, töltsd fel a projekt fájljait, majd a repository linkjét oszd meg a Teams felületen az oktatóval.
