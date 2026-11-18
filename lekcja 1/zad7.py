liczba = 7
dzien_tyg = int(input("Ile dni w tygodniu?: "))
if liczba == dzien_tyg:
    print("Poprawna odp")
else:
    dzien_tyg = int(input("Druga szansa: "))
    if liczba == dzien_tyg:
        print("Poprawna odp")
    else:
        print("Zła odp")
