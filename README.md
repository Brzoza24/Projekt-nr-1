# Listy wiązane, kolejka FIFO i stos LIFO

Aplikacja w języku Python z interfejsem graficznym (`tkinter`), umożliwiająca wykonywanie operacji oraz wizualizację struktur danych: listy jednokierunkowej, listy dwukierunkowej, listy cyklicznej jednokierunkowej, listy cyklicznej dwukierunkowej, kolejki FIFO oraz stosu LIFO.

---

## Wymagania

* **Python:** wersja 3.14
* **Biblioteki:** `tkinter` (nie wymaga instalacji zewnętrznych pakietów przez `pip`)
* **System operacyjny:** Windows 11

---

## Instrukcja uruchomienia

1. Umieść pliki projektu (`main.py`, `GUI.py`, `projekt.py`) w jednym folderze.
2. Otwórz terminal (lub wiersz poleceń) w katalogu z projektem.
3. Uruchom aplikację poleceniem w konsoli lub (`Shift+F10`):
   ```bash
   python main.py
    ```

## Przykłady testów operacji:
### Operacje na liście jednokierunkowej oraz walidacja danych.

* **Cel:** Sprawdzenie programu przy wpisaniu błędnych danych oraz poprawności wykonywania operacji(`Dodaj początek, Dodaj koniec, Szukaj`)

* **Kroki:**
  1. Wybierz z listy `Lista jednokierunkowa`.
  2. Wpisz błędny typ danych `String` np.:`abc` i kliknij przycisk `Dodaj początek`.
  3. Wpisz typ danych`int` np.:`5` i kliknij `Dodaj początek`, następnie wpisz `20` i kliknij przycisk `Dodaj koniec`.
  4. Wpisz `10` i kliknij `Szukaj`.
  5. Wpisz `20` i kliknij `Szukaj`.
* **Oczekiwany rezultat:**
    1. Dla błędnego typu danych, aplikacja wyświetli komunikat `Pole wymaga liczby całkowitej` lub `Brak elementu: 10`.
  2. W aplikacji pojawiają się połączone z sobą elementy 5->20 oraz zostanie wyświetlony poprawny komunikat dla poszczególnego dodawania.
  3. Po wykonaniu operacji `Szukaj` zostanie wyświetlony komunikat `Znaleziono element: 20`

### Kolejność operacji w kolejce FIFO (`Enqueue`, `Peek`, `Dequeue`)
* **Cel:** Sprawdzenie zasady *First In, First Out* oraz zmiany przycisków.
* **Kroki:**
  1. Wybierz z listy `Kolejka FIFO`.
  2. Dodaj za pomocą `Enqueue` kolejno: `1`, `2`, `3`.
  3. Kliknij `Peek`, a następnie `Dequeue`.
* **Oczekiwany rezultat:**
  1. Widoczne są wyłącznie przyciski `Enqueue`, `Dequeue`, `Peek`.
  2. `Peek` wyświetla `Peek (początek): 1` bez usuwania elementu.
  3. `Dequeue` usuwa `1`, pozostawiając `2 -> 3`.

### Wizualizacja pętli i usuwanie w liście cyklicznej dwukierunkowej
* **Cel:** Weryfikacja rysowania połączeń dwukierunkowych, łuku powrotnego oraz usuwania po wartości.
* **Kroki:**
  1. Wybierz z listy `Lista cykliczna dwukierunkowa`.
  2. Dodaj kolejno na koniec: `5`, `15`, `25`.
  3. Wpisz `15` i kliknij `Usuń wartość`.
* **Oczekiwany rezultat:**
  1. Między węzłami widoczne są podwójne strzałki w obie strony, a pod elementami rysuje się łuk łączący `25` z `5`.
  2. Po usunięciu `15` na ekranie pozostają `5` i `25` (`Liczba elementów: 2`), a łuk automatycznie skraca się do pozostałych dwóch węzłów.

### Usuwanie elementów z początku i końca listy
* **Cel:** Sprawdzenie poprawności działania przycisków `Usuń początek` i `Usuń koniec` oraz aktualizacji paska z informacją o stanie listy.
* **Kroki:**
  1. Wybierz z listy rozwijanej `Lista dwukierunkowa`.
  2. Dodaj kolejno na koniec liczby `10`, `20`, `30`.
  3. Kliknij `Usuń początek`.
  4. Kliknij `Usuń koniec`.
  5. Kliknij `Usuń początek` aby usunąć ostatni element.
* **Oczekiwany rezultat:**
  1. Po pierwszym usunięciu z początku znika `10`, wyświetla się komunikat `Usunięto element na początku`, a pozostają węzły `20` i `30`.
  2. Po usunięciu z końca znika `30`, wyświetla się komunikat `Usunięto element na końcu`, a zostaje tylko `20`.
  3. Po usunięciu ostatniego elementu płótno jest puste, a pasek stanu wskazuje `Pierwszy element to: -- Ostatni element to: --, Liczba elementów: 0`.


### Opis użytego AI do pisania aplikacji
* Układ interfejsu (`tkinter`): **Pomoc w rozmieszczeniu elementów aplikacji za pomocą .grid()**
* Wizualizacja metod: **Pomoc w rysowaniu poszczególnych węzłów i połączeń między nimi w metodzie `rysuj()`**