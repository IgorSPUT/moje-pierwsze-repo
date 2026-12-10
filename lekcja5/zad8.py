def wczytaj_wynik():
    while True:
        wynik = int(input())
        if 0 <= wynik <= 100:
            return wynik
        print("Niepoprawny wynik")

a = int(input())
wyniki = []

for i in range(a):
    wyniki.append(wczytaj_wynik())

print(f"Wyniki: {wyniki}")