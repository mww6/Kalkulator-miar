
import tkinter as tk
from tkinter import ttk, messagebox

jednostki = {
    "cisnienie": {
        "atm": 1.0,
        "bar": 0.986923,
        "hPa": 0.000986923,
        "N/m2": 9.86923e-6,
        "mmHg": 0.00131579,
        "psi": 0.068046,
    },
    "masa": {
        "kg": 1.0,
        "g": 0.001,
        "ct": 0.0002,
        "gr": 6.47989e-5,
        "lb": 0.453592,
        "oz": 0.0283495,
    },
    "objetosc": {
        "l": 1.0,
        "gal": 3.78541,
        "m3": 1000.0,
        "barylka": 158.987,
        "floz": 0.0295735,
    },
    "dlugosc": {
        "m": 1.0,
        "km": 1000.0,
        "cm": 0.01,
        "mm": 0.001,
        "ft": 0.3048,
        "in": 0.0254,
        "mil": 1609.34,
    },
}
# na początku było tak ale to  jest zbyt wole i długie
# skrot_do_kategorii = {
    # cisnienie
    #"atm":  ("cisnienie", "atm"),
    #"bar":  ("cisnienie", "bar"), itd
 #więc odwróciliśmy
# pętle i robimy nowy słownik gdzie kluczem jest ten skrót kg, cm itd
skrot_do_kategorii = {}
for kategoria, jednostki_w_kat in jednostki.items():

    for skrot in jednostki_w_kat:
        skrot_do_kategorii[skrot.lower()] = (kategoria, skrot)


def rozpoznaj_wejscie(tekst):
    tekst = tekst.strip()  # usuwamy spacje z poczatku i konca

    # szukamy miejsca gdzie konczy sie liczba a zaczyna jednostka

    i = 0
    while i < len(tekst) and (tekst[i].isdigit() or tekst[i] in ".,+-"):
        i += 1

    czesc_liczbowa = tekst[:i].replace(",", ".").strip()  # zamieniamy przecinek na kropke
    czesc_jednostki = tekst[i:].strip().lower()  # jednostke zapisujemy malymi literami
  #pętla idzie po tekście znak po znaku i szuka miejsca gdzie kończy się liczba a zaczyna jednostka, potem rozdziela to na dwie części

    # sprawdzamy czy uzytkownik w ogole cos wpisal
    if czesc_liczbowa == "":
        messagebox.showerror("Błąd", "Nie podałes żadnej liczby!")
        return None

    if czesc_jednostki == "":
        messagebox.showerror("Błąd", "Nie podałeś jednostki!")
        return None

    # probujemy zamienić tekst na liczbę, jeśli sie nie uda to błąd
    try:
        liczba = float(czesc_liczbowa)
    except ValueError:
        messagebox.showerror("Błąd", f"Niepoprawna liczba: {czesc_liczbowa}")
        return None

    # sprawdzamy czy taka jednostka w ogóle istnieje w naszym słowniku
    if czesc_jednostki not in skrot_do_kategorii:
        messagebox.showerror("Błąd", f"Nieznana jednostka: '{czesc_jednostki}'\nSprawź listę obsługiwanych jednostek.")
        return None

    # pobieramy kategorie i oryginalny skrót (z zachowaniem wielkości liter)
    kategoria, oryginalny_skrot = skrot_do_kategorii[czesc_jednostki]
    return liczba, kategoria, oryginalny_skrot  # zwracamy trzy wartości naraz


# wzór: wynik = wartosc * wspolczynnik_zrodlowy / wspolczynnik_docelowy
# np. 100 cm na m: 100 * 0.01 / 1.0 = 1.0 m

#najpierw sprowadzamy wartość do jednostki bazowej, a potem przeliczamy na docelową
def przelicz(wartosc, z_jednostki, na_jednostke, kategoria):
    wynik = wartosc * jednostki[kategoria][z_jednostki] / jednostki[kategoria][na_jednostke]
    return wynik

#funkcja czyści okno i rysuje trzy przyciski menu, każdy przycisk ma przypisaną funkcję która się odpala po kliknięciu

def pokaz_menu():
    # usuwamy wszystkie elementy z okna zeby narysować nowy widok
    for widget in okno.winfo_children():
        widget.destroy()

    # Label to po prostu tekst w okienku
    tk.Label(okno, text="Przelicznik Miar", font=("Arial", 20, "bold"),
             bg="#1e1e2e", fg="white").pack(pady=20)

    # Button  mowi co sie stanie po kliknieciu
    tk.Button(okno, text="1. Przelicz jednostke", width=25, font=("Arial", 12),
              command=pokaz_przelicznik, bg="#313244", fg="white",
              relief="flat", pady=6).pack(pady=5)

    tk.Button(okno, text="2. Wyswietl obslugiwane typy", width=25, font=("Arial", 12),
              command=pokaz_typy, bg="#313244", fg="white",
              relief="flat", pady=6).pack(pady=5)

    tk.Button(okno, text="3. Zakoncz program", width=25, font=("Arial", 12),
              command=okno.destroy, bg="#313244", fg="white",  # destroy zamyka okno
              relief="flat", pady=6).pack(pady=5)


# wyswietlanie listy wszystkich obsługiwanych jednostek

#ta funkcja po prostu wyświetla listę wszystkich obsługiwanych jednostek pogrupowanych według kategorii, i daje przycisk żeby wrócić do menu
def pokaz_typy():
    for widget in okno.winfo_children():
        widget.destroy()

    tk.Label(okno, text="Obsługiwane jednostki", font=("Arial", 16, "bold"),
             bg="#1e1e2e", fg="white").pack(pady=10)

    # slownik z ładnymi opisami do wyswietlenia
    opisy = {
        "cisnienie": "Ciśnienie: atm, bar, hPa, N/m2, mmHg, psi",
        "masa": "Masa: kg, g, ct, gr, lb, oz",
        "objetosc": "Objętość: l, gal, m3, barylka, floz",
        "dlugosc": "Długość: m, km, cm, mm, ft, in, mil",
    }

    # wyswietlamy każdy opis jako osobną etykiete
    for opis in opisy.values():
        tk.Label(okno, text=opis, font=("Arial", 11),
                 bg="#1e1e2e", fg="#cdd6f4", anchor="w", padx=20).pack(fill="x", pady=3)

    tk.Button(okno, text="Powrót do menu", font=("Arial", 11),
              command=pokaz_menu, bg="#313244", fg="white",
              relief="flat", pady=5).pack(pady=20)


def pokaz_przelicznik():
    for widget in okno.winfo_children():
        widget.destroy()

    tk.Label(okno, text="Przelicz jednostkę", font=("Arial", 16, "bold"),
             bg="#1e1e2e", fg="white").pack(pady=10)

    tk.Label(okno, text='Podaj wartość z jednostką (np. "1 cm", "3.5 kg"):',
             font=("Arial", 11), bg="#1e1e2e", fg="#cdd6f4").pack()

    # Entry to pole tekstowe do wpisywania czegoś przez użytkownika
    pole_wejscie = tk.Entry(okno, font=("Arial", 13), width=25,
                            bg="#313244", fg="white", insertbackground="white", relief="flat", bd=5)
    pole_wejscie.pack(pady=6)

    # tutaj bedziemy pokazywac jaka kategoria zostala wykryta
    lbl_kategoria = tk.Label(okno, text="", font=("Arial", 11, "italic"),
                             bg="#1e1e2e", fg="#a6e3a1")
    lbl_kategoria.pack()

    tk.Label(okno, text="Na co przeliczyć?", font=("Arial", 11),
             bg="#1e1e2e", fg="#cdd6f4").pack(pady=(10, 2))

    # Combobox to rozwijana lista z opcjami
    combo = ttk.Combobox(okno, state="disabled", font=("Arial", 12), width=22)
    combo.pack()  # disabled bo na początku lista jest zablokowana odblokuje sie jak program ozpozna jednostke

    # tutaj wyswietlimy wynik przeliczenia
    lbl_wynik = tk.Label(okno, text="", font=("Arial", 13, "bold"),
                         bg="#1e1e2e", fg="#f38ba8")
    lbl_wynik.pack(pady=10)

    # Pusty słownik który służy do przekazywania danych między dwoma przyciskami
    # Pierwszy przycisk zapisuje tu liczbę, kategorię i skrót drugi przycisk potem to odczytuje i przelicza
    dane = {}

    # ta funkcja odpala sie po kliknieciu Rozpoznaj

    def kliknij_rozpoznaj():

        wynik = rozpoznaj_wejscie(pole_wejscie.get())

        # pole_wejscie.get() pobiera tekst który użytkownik wpisał w polu
        # Przekazujemy to do funkcji rozpoznaj_wejscie
        # ona zwraca albo trzy wartości albo None jak był błąd
        if wynik is None:
            return

        # rozpakowujemy trzy wartosci zwrocone przez funkcje
        liczba, kategoria, skrot = wynik

        # zapisujemy do slownika zeby druga funkcja tez miala dostep
        dane["liczba"] = liczba
        dane["kategoria"] = kategoria
        dane["skrót"] = skrot

        # aktualizujemy etykiete zeby uzytkownik widzial co zostalo wykryte
        lbl_kategoria.config(text=f"Wykryto: {kategoria}, jednostka: {skrot}")
        lbl_wynik.config(text="")  # czyscimy stary wynik

        # wypelniamy liste rozwijana jednostkami z tej samej kategorii
        # ale bez jednostki zrodlowej (nie ma sensu przeliczac kg na kg)

        dostepne = []
        for s in jednostki[kategoria]:
            if s != skrot:
                dostepne.append(s)
        combo.config(values=dostepne, state="readonly")
        combo.set(dostepne[0])  # ustawiamy pierwsza opcje jako domyslna

        # odblokowujemy przycisk "Przelicz" dopiero teraz
        btn_przelicz.config(state="normal")

    # ta funkcja odpala sie po kliknieciu "Przelicz"
    #funkcja pobiera dane ze słownika który wypełnił poprzedni przycisk, wywołuje przeliczenie i wyświetla wynik

    def kliknij_przelicz():
        if not dane:
            return

        jednostka_docelowa = combo.get()  # pobieramy co uzytkownik wybral z listy
        wynik = przelicz(dane["liczba"], dane["skrót"], jednostka_docelowa, dane["kategoria"])

        # wynik do 3 miejsc po przecinku i wyswietlamy
        lbl_wynik.config(text=f"{dane['liczba']} {dane['skrót']}  =  {wynik:.3f} {jednostka_docelowa}")

    # przyciski  najpierw rozpoznaj, potem przelicz
    tk.Button(okno, text="Rozpoznaj jednostke", font=("Arial", 11),
              command=kliknij_rozpoznaj, bg="#89b4fa", fg="#1e1e2e",
              relief="flat", pady=5).pack(pady=4)

    # przycisk przelicz jest na poczatku zablokowany (state="disabled")
    # odblokowuje sie dopiero po poprawnym rozpoznaniu jednostki
    btn_przelicz = tk.Button(okno, text="Przelicz", font=("Arial", 11),
                             command=kliknij_przelicz, bg="#a6e3a1", fg="#1e1e2e",
                             relief="flat", pady=5, state="disabled")
    btn_przelicz.pack(pady=4)

    tk.Button(okno, text="Powrót do menu", font=("Arial", 11),
              command=pokaz_menu, bg="#313244", fg="white",
              relief="flat", pady=5).pack(pady=10)

#wyświetlanie tego wszystkiego
okno = tk.Tk()  # tworzymy okno
okno.title("Przelicznik Miar")  # tytul okna
okno.geometry("460x400")  # rozmiar okna
okno.resizable(False, False)  # blokujemy zmiane rozmiaru 1 false szerokość 2 wysokość
okno.configure(bg="#1e1e2e")  # kolor tla

pokaz_menu()  # pokazujemy menu glowne jako pierwszy widok

okno.mainloop()  # uruchamiamy petle, bez tego okno sie zamknie
