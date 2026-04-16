prijs = 125
if prijs > 150:
  prijs=prijs*1.19
else:
  prijs=prijs*1.16
print("Nieuwe prijs "+ str(prijs))

spaargeld = int(input('hoeveel spaargeld heb je'))
scooter = 1500

if scooter - spaargeld > 500:
  print('je kunt beter een baantje gaan zoeken')
elif scooter - spaargeld <= 0:
  print('je hebt genoeg')
else:
  print('je hebt nog net niet genoeg')