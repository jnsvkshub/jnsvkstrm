import math
while True:
    tal = int(input("Skriv ett tal (0 för att sluta): "))
    if tal == 0:
        break
    if tal > 20:
        print("Kvadratroten är:", math.sqrt(tal))
    else:
        print("Kvadraten är:", pow(tal, 2))