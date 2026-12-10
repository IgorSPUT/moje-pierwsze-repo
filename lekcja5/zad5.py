def czy_parzysta(liczba):
    return liczba % 2 == 0 

a = int(input())

if czy_parzysta(a):
    print("Parzysta")
else:
    print("Nieparzysta")