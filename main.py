import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox

from szmg_modul import SZMGHibajegy, szmg_validal_hibajegy, szmg_kovetkezo_azonosito


FAJLNEV = "hibajegyek.csv"
MEZOK = ["azonosito", "cim", "leiras", "kategoria", "prioritas", "allapot", "letrehozva"]


class HibajegyKezeloApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SZMG IT hibajegykezelő")
        self.root.geometry("1050x650")
        self.root.minsize(850, 550)
        self.hibajegyek = []
        self.kivalasztott_azonosito = None
        self._felulet_letrehozasa()
        self.adatok_betoltese()
        self.lista_frissitese()

    def _felulet_letrehozasa(self):
        fejlec = ttk.Frame(self.root, padding=12)
        fejlec.pack(fill="x")
        ttk.Label(fejlec, text="IT HIBAJEGYKEZELŐ", font=("Arial", 19, "bold")).pack(anchor="w")
        ttk.Label(fejlec, text="Hibák rögzítése, keresése és nyomon követése").pack(anchor="w", pady=(3, 0))

        tartalom = ttk.Frame(self.root, padding=(12, 0, 12, 12))
        tartalom.pack(fill="both", expand=True)

        urlap = ttk.LabelFrame(tartalom, text="Hibajegy adatai", padding=10)
        urlap.pack(side="left", fill="y", padx=(0, 12))

        ttk.Label(urlap, text="Hiba címe").grid(row=0, column=0, sticky="w", pady=(0, 4))
        self.cim_bevitel = ttk.Entry(urlap, width=34)
        self.cim_bevitel.grid(row=1, column=0, sticky="ew", pady=(0, 10))

        ttk.Label(urlap, text="Leírás").grid(row=2, column=0, sticky="w", pady=(0, 4))
        self.leiras_bevitel = tk.Text(urlap, width=34, height=7, wrap="word")
        self.leiras_bevitel.grid(row=3, column=0, sticky="ew", pady=(0, 10))

        ttk.Label(urlap, text="Kategória").grid(row=4, column=0, sticky="w", pady=(0, 4))
        self.kategoria_valaszto = ttk.Combobox(urlap, values=["Hardver", "Szoftver", "Hálózat", "Hozzáférés", "Egyéb"], state="readonly")
        self.kategoria_valaszto.current(0)
        self.kategoria_valaszto.grid(row=5, column=0, sticky="ew", pady=(0, 10))

        ttk.Label(urlap, text="Prioritás").grid(row=6, column=0, sticky="w", pady=(0, 4))
        self.prioritas_valaszto = ttk.Combobox(urlap, values=["Alacsony", "Közepes", "Magas", "Kritikus"], state="readonly")
        self.prioritas_valaszto.current(1)
        self.prioritas_valaszto.grid(row=7, column=0, sticky="ew", pady=(0, 10))

        ttk.Label(urlap, text="Állapot").grid(row=8, column=0, sticky="w", pady=(0, 4))
        self.allapot_valaszto = ttk.Combobox(urlap, values=["Nyitott", "Folyamatban", "Lezárt"], state="readonly")
        self.allapot_valaszto.current(0)
        self.allapot_valaszto.grid(row=9, column=0, sticky="ew", pady=(0, 12))

        ttk.Button(urlap, text="Új hibajegy mentése", command=self.uj_hibajegy).grid(row=10, column=0, sticky="ew", pady=3)
        ttk.Button(urlap, text="Kijelölt módosítása", command=self.hibajegy_modositasa).grid(row=11, column=0, sticky="ew", pady=3)
        ttk.Button(urlap, text="Kijelölt törlése", command=self.hibajegy_torlese).grid(row=12, column=0, sticky="ew", pady=3)
        ttk.Button(urlap, text="Űrlap ürítése", command=self.urlap_uritese).grid(row=13, column=0, sticky="ew", pady=3)

        jobb = ttk.Frame(tartalom)
        jobb.pack(side="right", fill="both", expand=True)

        kereses = ttk.Frame(jobb)
        kereses.pack(fill="x", pady=(0, 8))
        ttk.Label(kereses, text="Keresés:").pack(side="left")
        self.kereses_bevitel = ttk.Entry(kereses)
        self.kereses_bevitel.pack(side="left", fill="x", expand=True, padx=8)
        self.kereses_bevitel.bind("<KeyRelease>", self.kereses_esemeny)
        ttk.Button(kereses, text="Keresés", command=self.lista_frissitese).pack(side="left")
        ttk.Button(kereses, text="Összes", command=self.osszes_megjelenitese).pack(side="left", padx=(6, 0))

        oszlopok = ("azonosito", "cim", "kategoria", "prioritas", "allapot", "letrehozva")
        self.tabla = ttk.Treeview(jobb, columns=oszlopok, show="headings", selectmode="browse")
        fejlecek = {
            "azonosito": "Azonosító",
            "cim": "Hiba címe",
            "kategoria": "Kategória",
            "prioritas": "Prioritás",
            "allapot": "Állapot",
            "letrehozva": "Létrehozva"
        }
        meretek = {"azonosito": 90, "cim": 220, "kategoria": 105, "prioritas": 85, "allapot": 105, "letrehozva": 125}
        for oszlop in oszlopok:
            self.tabla.heading(oszlop, text=fejlecek[oszlop])
            self.tabla.column(oszlop, width=meretek[oszlop], minwidth=65)
        self.tabla.pack(fill="both", expand=True)
        self.tabla.bind("<<TreeviewSelect>>", self.kivalasztas_esemeny)

        also = ttk.Frame(jobb, padding=(0, 8, 0, 0))
        also.pack(fill="x")
        self.statusz = ttk.Label(also, text="0 hibajegy")
        self.statusz.pack(side="left")
        ttk.Button(also, text="Adatok mentése", command=self.adatok_mentese).pack(side="right")

    def adatok_betoltese(self):
        self.hibajegyek = []
        if not os.path.exists(FAJLNEV):
            return
        try:
            with open(FAJLNEV, "r", newline="", encoding="utf-8-sig") as fajl:
                olvaso = csv.DictReader(fajl)
                for sor in olvaso:
                    if all(mezo in sor for mezo in MEZOK):
                        self.hibajegyek.append(sor)
        except (OSError, csv.Error) as hiba:
            messagebox.showerror("Betöltési hiba", f"Az adatok nem olvashatók be: {hiba}")

    def adatok_mentese(self):
        try:
            with open(FAJLNEV, "w", newline="", encoding="utf-8-sig") as fajl:
                iro = csv.DictWriter(fajl, fieldnames=MEZOK)
                iro.writeheader()
                iro.writerows(self.hibajegyek)
            messagebox.showinfo("Mentés", "A hibajegyek mentése sikeres.")
        except (OSError, csv.Error) as hiba:
            messagebox.showerror("Mentési hiba", f"Az adatok mentése nem sikerült: {hiba}")

    def uj_hibajegy(self):
        cim = self.cim_bevitel.get()
        leiras = self.leiras_bevitel.get("1.0", "end").strip()
        ervenyes, uzenet = szmg_validal_hibajegy(cim, leiras)
        if not ervenyes:
            messagebox.showwarning("Hiányzó vagy hibás adat", uzenet)
            return
        azonosito = szmg_kovetkezo_azonosito(self.hibajegyek)
        hibajegy = SZMGHibajegy(
            azonosito, cim, leiras, self.kategoria_valaszto.get(),
            self.prioritas_valaszto.get(), self.allapot_valaszto.get()
        )
        self.hibajegyek.append(hibajegy.adatsor())
        self.adatok_mentese_csendben()
        self.lista_frissitese()
        self.urlap_uritese()
        messagebox.showinfo("Siker", f"A(z) {azonosito} azonosítójú hibajegy létrejött.")

    def hibajegy_modositasa(self):
        kijeloles = self.tabla.selection()
        if not kijeloles:
            messagebox.showwarning("Nincs kijelölés", "Először válassz ki egy hibajegyet.")
            return
        cim = self.cim_bevitel.get()
        leiras = self.leiras_bevitel.get("1.0", "end").strip()
        ervenyes, uzenet = szmg_validal_hibajegy(cim, leiras)
        if not ervenyes:
            messagebox.showwarning("Hiányzó vagy hibás adat", uzenet)
            return
        azonosito = self.tabla.item(kijeloles[0], "values")[0]
        for hibajegy in self.hibajegyek:
            if hibajegy["azonosito"] == azonosito:
                hibajegy.update({
                    "cim": cim.strip(),
                    "leiras": leiras,
                    "kategoria": self.kategoria_valaszto.get(),
                    "prioritas": self.prioritas_valaszto.get(),
                    "allapot": self.allapot_valaszto.get()
                })
                break
        self.adatok_mentese_csendben()
        self.lista_frissitese()
        messagebox.showinfo("Siker", "A kijelölt hibajegy módosítása megtörtént.")

    def hibajegy_torlese(self):
        kijeloles = self.tabla.selection()
        if not kijeloles:
            messagebox.showwarning("Nincs kijelölés", "Először válassz ki egy hibajegyet.")
            return
        azonosito = self.tabla.item(kijeloles[0], "values")[0]
        if messagebox.askyesno("Törlés megerősítése", f"Biztosan törlöd a(z) {azonosito} hibajegyet?"):
            self.hibajegyek = [h for h in self.hibajegyek if h["azonosito"] != azonosito]
            self.adatok_mentese_csendben()
            self.lista_frissitese()
            self.urlap_uritese()

    def kivalasztas_esemeny(self, esemeny=None):
        kijeloles = self.tabla.selection()
        if not kijeloles:
            return
        azonosito = self.tabla.item(kijeloles[0], "values")[0]
        for hibajegy in self.hibajegyek:
            if hibajegy["azonosito"] == azonosito:
                self.cim_bevitel.delete(0, "end")
                self.cim_bevitel.insert(0, hibajegy["cim"])
                self.leiras_bevitel.delete("1.0", "end")
                self.leiras_bevitel.insert("1.0", hibajegy["leiras"])
                self.kategoria_valaszto.set(hibajegy["kategoria"])
                self.prioritas_valaszto.set(hibajegy["prioritas"])
                self.allapot_valaszto.set(hibajegy["allapot"])
                break

    def lista_frissitese(self):
        keresett = self.kereses_bevitel.get().strip().lower()
        for elem in self.tabla.get_children():
            self.tabla.delete(elem)
        talalatok = 0
        for hibajegy in self.hibajegyek:
            keresesi_szoveg = " ".join(str(hibajegy.get(k, "")) for k in MEZOK).lower()
            if keresett in keresesi_szoveg:
                self.tabla.insert("", "end", values=(
                    hibajegy["azonosito"], hibajegy["cim"], hibajegy["kategoria"],
                    hibajegy["prioritas"], hibajegy["allapot"], hibajegy["letrehozva"]
                ))
                talalatok += 1
        self.statusz.config(text=f"{talalatok} megjelenített hibajegy / {len(self.hibajegyek)} összesen")

    def kereses_esemeny(self, esemeny=None):
        self.lista_frissitese()

    def osszes_megjelenitese(self):
        self.kereses_bevitel.delete(0, "end")
        self.lista_frissitese()

    def urlap_uritese(self):
        self.cim_bevitel.delete(0, "end")
        self.leiras_bevitel.delete("1.0", "end")
        self.kategoria_valaszto.current(0)
        self.prioritas_valaszto.current(1)
        self.allapot_valaszto.current(0)
        self.tabla.selection_remove(self.tabla.selection())

    def adatok_mentese_csendben(self):
        try:
            with open(FAJLNEV, "w", newline="", encoding="utf-8-sig") as fajl:
                iro = csv.DictWriter(fajl, fieldnames=MEZOK)
                iro.writeheader()
                iro.writerows(self.hibajegyek)
        except (OSError, csv.Error) as hiba:
            messagebox.showerror("Mentési hiba", f"Az adatok mentése nem sikerült: {hiba}")


if __name__ == "__main__":
    ablak = tk.Tk()
    alkalmazas = HibajegyKezeloApp(ablak)
    ablak.mainloop()
