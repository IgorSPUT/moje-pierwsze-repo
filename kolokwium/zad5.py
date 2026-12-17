n = int(input())
wyniki=[]

for i in range(n):
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    wyniki.append(wynik)
       

p = int(input("Podaj prog zaliczenia: "))
suma = 0
prog = 0

for wynik in wyniki:
    if wynik >=p:
        suma += wynik
        prog += 1 

print(f"Wyniki: {wyniki}")
print(f"Co najmniej próg: {prog}")
print(f"Suma wyników: {suma}")

