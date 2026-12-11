import tkinter as tk
from tkinter import ttk
from projekt import (SinglyLinkedList, DoublyLinkedList, CircularSinglyLinkedList, CircularDoubleLinkedList, QueueFIFO,
                     StackLIFO, )
class WizualizacjaApk:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Listy wiązane, kolejka FIFO i stos LIFO")
        self.root.geometry("1000x450")

        self.struktury = {
            "Lista jednokierunkowa": SinglyLinkedList,
            "Lista dwukierunkowa": DoublyLinkedList,
            "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList,
            "Lista cykliczna dwukierunkowa": CircularDoubleLinkedList,
            "Kolejka FIFO": QueueFIFO,
            "Stos LIFO": StackLIFO,
        }

        self.interfejs()
        self.aktualizuj_wybor()
        self.przyciski()
        self.rysuj()
        self.root.mainloop()

    def interfejs(self):
        label = tk.Label(self.root, text="Witaj w aplikacji!", font=("Arial", 16))
        label.pack()

        self.ramka_gora = tk.Frame(self.root)
        self.ramka_gora.pack(anchor="w", padx=10, pady=5)

        self.label = tk.Label(self.ramka_gora, text="Wybierz z listy!").grid(row=0, column=0, sticky="w")
        self.label = tk.Label(self.ramka_gora, text="Wpisz liczbę całkowitą!").grid(row=0, column=1, sticky="w")

        self.combo = ttk.Combobox(self.ramka_gora, values=list(self.struktury.keys()), state="readonly")
        self.combo.set("Lista jednokierunkowa")
        self.combo.grid(row=1, column=0)
        self.combo.bind("<<ComboboxSelected>>", self.aktualizuj_wybor)

        self.pole_tekstowe = ttk.Entry(self.ramka_gora)
        self.pole_tekstowe.grid(row=1, column=1, sticky="w")

        self.ramka_przyciskow = tk.Frame(self.root)
        self.ramka_przyciskow.pack()

        self.canvas = tk.Canvas(self.root)
        self.canvas.pack(fill=tk.X)

        self.etykieta = tk.Label(self.root, text=f"Wybrano: {self.combo.get()}")
        self.etykieta.pack()

        self.informacja = tk.Label(self.root, text="")
        self.informacja.pack()

        self.etykieta_wynik = tk.Label(self.root, text="")
        self.etykieta_wynik.pack()

    def aktualizuj_wybor(self, event=None):
        self.etykieta.config(text=f"Wybrano: {self.combo.get()}")
        self.obiekt = self.struktury[self.combo.get()]()
        self.przyciski()  # aktualizacja przycisków dla poszczególnego wyboru z listy rozwijanej
        self.rysuj()

    def pobierz_wartosc(self):
        tekst = self.pole_tekstowe.get()
        try:
            liczba = int(tekst)
            self.etykieta_wynik.config(text=f"Wpisana liczba: {liczba}")
            return liczba
        except ValueError:
            self.etykieta_wynik.config(text="Pole wymaga liczby całkowitej!")
            return None

    def liczby(self):
        if self.tekst == "" or self.tekst.isdigit():
            return True
        else:
            return False

    def przyciski(self):
        for widget in self.ramka_przyciskow.winfo_children():
            widget.destroy()

        akcje = {
            "Dodaj początek": self.dodaj_poczatek,
            "Dodaj koniec": self.dodaj_koniec,
            "Usuń początek": self.usun_poczatek,
            "Usuń koniec": self.usun_koniec,
            "Usuń wartość": self.usun_wartosc,
            "Szukaj": self.szukaj,
            "Enqueue": self.enqueue,
            "Dequeue": self.dequeue,
            "Peek": self.peek,
            "Push": self.push,
            "Pop": self.pop
        }
        wybrana = self.combo.get()

        if wybrana == "Kolejka FIFO":
            nazwy = ["Enqueue", "Dequeue", "Peek"]
        elif wybrana == "Stos LIFO":
            nazwy = ["Push", "Pop"]
        else:
            nazwy = ["Dodaj początek", "Dodaj koniec", "Usuń początek", "Usuń koniec", "Usuń wartość", "Szukaj"]
        for nazwa in nazwy:
            tk.Button(self.ramka_przyciskow, text=nazwa, command=akcje.get(nazwa)).pack(side=tk.LEFT, padx=5)

    # Funkcje przycisków(zwykłe)
    def dodaj_poczatek(self):
        wartosc = self.pobierz_wartosc()
        if wartosc is not None:
            self.znaleziona = None
            self.obiekt.add_at_beginning(wartosc)
            self.rysuj()
            self.etykieta_wynik.config(text=f"Dodano element na początku: {wartosc}")
            # print(self.obiekt.to_list())

    def dodaj_koniec(self):
        wartosc = self.pobierz_wartosc()
        if wartosc is not None:
            self.znaleziona = None
            self.obiekt.add_at_end(wartosc)
            self.rysuj()
            self.etykieta_wynik.config(text=f"Dodano element na końcu: {wartosc}")
            # print(self.obiekt.to_list())

    def usun_poczatek(self):
        wynik = self.obiekt.remove_from_beginning()
        self.rysuj()
        # print("Usunieto: ", wynik, "Aktualna wartosc: ", self.obiekt.to_list())
        if wynik is not None:
            self.etykieta_wynik.config(text="Usunięto element na początku")
        else:
            self.etykieta_wynik.config(text="Błąd: Lista jest pusta!")

    def usun_koniec(self):
        wynik = self.obiekt.remove_from_end()
        # print("Usunieto: ", wynik, "Aktualna wartosc: ", self.obiekt.to_list())
        self.rysuj()
        if wynik is not None:
            self.etykieta_wynik.config(text="Usunięto element na początku")
        else:
            self.etykieta_wynik.config(text="Błąd: Lista jest pusta!")

    def usun_wartosc(self):
        wartosc = self.pobierz_wartosc()
        if wartosc is not None:
            wynik = self.obiekt.remove_value(wartosc)
            # print("Usunieto: ", wynik, "Aktualna wartosc: ", self.obiekt.to_list())
            self.rysuj()
            if wynik is not None:
                self.etykieta_wynik.config(text=f"Usunięto element o wartości: {wartosc}")
            else:
                self.etykieta_wynik.config(text=f"Nie znaleziono elementu: {wartosc}")

    def szukaj(self):
        wartosc = self.pobierz_wartosc()
        if wartosc is not None:
            wynik = self.obiekt.find(wartosc)
            if wynik is not None:
                self.etykieta_wynik.config(text=f"Znaleziono element: {wartosc}")
            else:
                self.etykieta_wynik.config(text=f"Brak elementu: {wartosc}")

    # Przyciski FIFO LIFO

    # Przyciski dla FIFO
    def enqueue(self):
        wartosc = self.pobierz_wartosc()
        if wartosc is not None:
            self.obiekt.enqueue(wartosc)
            # print(self.obiekt.to_list())
            self.rysuj()
            self.etykieta_wynik.config(text=f"Dodano element: {wartosc}")

    def dequeue(self):
        wynik = self.obiekt.dequeue()
        # print("Usunieto: ", wynik, "Aktualna wartosc: ", self.obiekt.to_list())
        self.rysuj()
        self.etykieta_wynik.config(text="Usunięto element na początku")

    def peek(self):
        wynik = self.obiekt.peek()
        # print("Peek: ", wynik)
        self.etykieta_wynik.config(text=f"Peek (początek): {wynik}")

    # Przyciski dla LIFO
    def push(self):
        wartosc = self.pobierz_wartosc()
        if wartosc is not None:
            self.obiekt.push(wartosc)
            # print(self.obiekt.to_list())
            self.rysuj()
            self.etykieta_wynik.config(text=f"Dodano element: {wartosc}")

    def pop(self):
        wynik = self.obiekt.pop()
        # print("Usunieto: ", wynik, "Aktualna wartosc: ", self.obiekt.to_list())
        self.rysuj()
        self.etykieta_wynik.config(text="Usunięto element")

    def rysuj(self):
        self.canvas.delete("all")
        elementy = self.obiekt.to_list()
        ilosc = len(elementy)
        if ilosc > 0:
            pierwszy = elementy[0]
            ostatni = elementy[-1]
        else:
            pierwszy = "--"
            ostatni = "--"

        self.informacja.config(
            text=f"Pierwszy element to: {pierwszy} Ostatni element to: {ostatni}, Liczba elementów: {ilosc}")

        x = 20
        y = 100
        for i, val in enumerate(elementy):
            self.canvas.create_rectangle(x, y, x + 50, y + 40, fill="lightblue")
            self.canvas.create_text(x + 25, y + 20, text=str(val), font=("Arial", 12))

            if i < len(elementy) - 1:
                wybrana = self.combo.get()
                if "dwukierunkowa" in wybrana:
                    self.canvas.create_line(x + 50, y + 13, x + 80, y + 13, arrow=tk.LAST)
                    self.canvas.create_line(x + 50, y + 27, x + 80, y + 27, arrow=tk.FIRST)
                else:
                    self.canvas.create_line(x + 50, y + 20, x + 80, y + 20, arrow=tk.LAST)

            x += 80
        wybrana = self.combo.get()
        if "cykliczna" in wybrana and ilosc > 0:
            grot = tk.BOTH if "dwukierunkowa" in self.combo.get() else tk.LAST
            srodek_x = (45 + x - 55) / 2  # środek między pierwszym a ostatnim klockiem
            self.canvas.create_line(
                x - 55, y + 40,  # dół ostatniego klocka
                srodek_x, y + 80,  # punkt wygięcia łuku na dole
                45, y + 40,  # dół pierwszego klocka
                smooth=True, arrow=grot
            )
        # if "cykliczna" in wybrana and ilosc > 0:
        # self.canvas.create_line(x - 30, y + 20, x, y + 20, arrow=tk.LAST)
        # self.canvas.create_text(x + 25, y + 20, text="początek", font=("Arial", 9))
