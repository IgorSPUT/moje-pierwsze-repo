def suma_liczb(liczby):
    suma = 0
    for element in  liczby:
        suma += element
    return suma

a = int(input())
lista =[]

for i in range(a):
    lista.append(int(input()))

wynik = suma_liczb(lista)
print(wynik)
                 