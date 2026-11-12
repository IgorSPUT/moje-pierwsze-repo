punkty = int(input("Podaj liczbę punktów: "))

if punkty >= 10:
    print("Zaliczone")
else:
    print ("Niezaliczone")
    print(f"Brakuje: {10 - punkty}")
    