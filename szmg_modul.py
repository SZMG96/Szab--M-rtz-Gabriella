import re
from datetime import datetime


class SZMGHibajegy:
    def __init__(self, azonosito, cim, leiras, kategoria, prioritas, allapot="Nyitott", letrehozva=None):
        self.azonosito = str(azonosito)
        self.cim = cim.strip()
        self.leiras = leiras.strip()
        self.kategoria = kategoria
        self.prioritas = prioritas
        self.allapot = allapot
        self.letrehozva = letrehozva or datetime.now().strftime("%Y-%m-%d %H:%M")

    def adatsor(self):
        return {
            "azonosito": self.azonosito,
            "cim": self.cim,
            "leiras": self.leiras,
            "kategoria": self.kategoria,
            "prioritas": self.prioritas,
            "allapot": self.allapot,
            "letrehozva": self.letrehozva
        }


def szmg_validal_hibajegy(cim, leiras):
    if not cim.strip():
        return False, "A hibajegy címe nem lehet üres."
    if len(cim.strip()) < 3:
        return False, "A hibajegy címe legalább 3 karakter legyen."
    if not leiras.strip():
        return False, "A hiba leírása nem lehet üres."
    return True, ""


def szmg_kovetkezo_azonosito(hibajegyek):
    legnagyobb = 0
    for hibajegy in hibajegyek:
        szam = re.search(r"\\d+", str(hibajegy.get("azonosito", "")))
        if szam:
            legnagyobb = max(legnagyobb, int(szam.group()))
    return f"H-{legnagyobb + 1:04d}"
