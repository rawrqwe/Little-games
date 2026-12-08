import sqlite3
from pathlib import Path
from decimal import Decimal

sciezka_bazy = Path(__file__).with_name("wydatki.db")

poloczone = sqlite3.connect(sciezka_bazy)
poloczone.execute("""
    CREATE TABLE IF NOT EXISTS wydatki (
        id INTEGER PRIMARY KEY,
        opis TEXT,
        kwota_w_groszach INTEGER
    )
""")

kursor = poloczone.execute("PRAGMA table_info(wydatki)")
nazwa_kolumn = [wiersz[1] for wiersz in kursor]

if "data_wydatku" not in nazwa_kolumn:
    poloczone.execute("ALTER TABLE wydatki ADD COLUMN data_wydatku TEXT")
    poloczone.commit()

opis = input("Podaj opis wydatku: ")
tekst_kwoty = input("Podaj kwotę w złotych: ")
kwota_w_zlotych = Decimal(tekst_kwoty.replace(",", "."))
kwota_w_groszach = int(kwota_w_zlotych * 100)
data_wydatku = input("Podaj datę wydatku (RRRR-MM-DD): ").strip()


poloczone.execute(
    "INSERT INTO wydatki (opis, kwota_w_groszach, data_wydatku) VALUES (?,?,?)",
    (opis, kwota_w_groszach, data_wydatku),
)
poloczone.commit()

wynik = poloczone.execute("SELECT opis, kwota_w_groszach, data_wydatku FROM wydatki")

for opis, kwota_w_groszach, data_wydatku in wynik:
    print(f"{data_wydatku or 'brak daty'} | {opis}: {kwota_w_groszach / 100:.2f} zł")

poloczone.close()
