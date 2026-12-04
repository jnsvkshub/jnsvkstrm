ratt_tal = 70
while True:
    gissning = int(input("Gissa: "))
    if gissning == ratt_tal:
        print("Grattis!")
        break
    else:
        print("Fel, försök igen.")