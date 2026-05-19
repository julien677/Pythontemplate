lijst1 = []

for i in range(5):
    waarde = int(input(f"Voer waarde {i + 1} in: "))
    lijst1.append(waarde)

lijst2 = [11, 9, 19, 13, 17]

lijst1.extend(lijst2)

lijst1.sort()

for getal in lijst1:
    print(getal)
