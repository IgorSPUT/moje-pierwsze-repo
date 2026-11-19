n = int(input())
poprawne = 0

for liczba in range(1, n+1):
    print(f"Podaj kwadrat liczby {liczba}")
    proby = 0
    odgatniete = False

    while proby < 3 and not odgatniete:
        odp = int(input())
        proby +=1
        if odp == liczba * liczba:
            print("Poprawna odpowiedz")
            odgatniete=True
            poprawne += 1
        else:
            print("Bledna odpowiedz")

print(f"Poprawnie rozwiazane: {poprawne}")

