def bereken_prijs(aantal, prijs_per_stuk):
  return aantal * prijs_per_stuk

snack = input("Wat is je favoriete snack? ")
prijs_snack = float(input("Wat kost deze snack? "))

drankje = input("Wat is je favoriete drankje? ")
prijs_drankje = float(input("Wat kost dit drankje? "))

producten = [(snack, prijs_snack), (drankje, prijs_drankje)]

while True:
  aantal = int(input("Hoeveel combo's wil je? "))
  if aantal > 0:
      break
  else:
      print("Voer een geldig aantal in (groter dan 0).")

totaal = bereken_prijs(aantal, prijs_snack + prijs_drankje)

if totaal > 20:
  korting = totaal * 0.10
  totaal -= korting
  print("Je krijgt 10% korting!")

print("Bestelling:", producten)
print("Totaalprijs: €", round(totaal, 2))