def dodatnie(liczby):
    wynik = []
    for element in liczby:
        if element > 0:
            wynik.append(element)
    return wynik

a = int(input())
oryginalna =[]

for i in range(a):
    oryginalna.append(int(input()))

przefiltrowna = dodatnie(oryginalna)

print(f"Oryginalna: {oryginalna}")
print(f"przefiltrowana: {przefiltrowna}")