import sqlite3
from pathlib import Path

sciezka_bazy = Path(__file__).with_name("wydatki.db")

polaczenie = sqlite3.connect(sciezka_bazy)

kursor = polaczenie.execute("SELECT COUNT(*) FROM wydatki")

# wynik = kursor.fetchall()
# print(wynik)

(liczba_wydatkow,) = kursor.fetchone()
print(f"Liczba wydatków: {liczba_wydatkow}")


wybor = input("Jaki wydatek chcesz podsumować?: ").strip()
wydatek = polaczenie.execute(
    "SELECT COALESCE(SUM(kwota_w_groszach), 0) FROM wydatki WHERE opis = ?",
    (wybor,),
)
(suma_w_groszach,) = wydatek.fetchone()
print(f"Łącznie za {wybor}: {suma_w_groszach / 100:.2f} zł")


polaczenie.close()
