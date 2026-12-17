n = int(input())
liczby=[]

for i in range(n):
    liczby.append(int(input()))

najwieksza = liczby[0]
indeks=0

for i in range(n):
    if liczby [i] > najwieksza:
        najwieksza = liczby[i]
        indeks = i +1

print(f"Najwieksza: {najwieksza}")
print(f"Indeks: {indeks}")


