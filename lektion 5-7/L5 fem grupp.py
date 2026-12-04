n = int(input("Skriv en siffra: "))  # användaren matar in ett tal

# Startvärden
summa = 0
raknare = 1

while raknare <= n:
    summa = summa + raknare
    raknare = raknare + 1   # öka räknaren med 1

print("Summan är:", summa)