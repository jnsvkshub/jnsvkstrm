val = ""
while val != "q":
    tal1 = float(input("Skriv första talet: "))
    raknesatt = input("Skriv in räknesätt (+, -, *, /): ")
    tal2 = float(input("Skriv andra talet: "))
    if raknesatt == "+":
        print(tal1 + tal2)
    elif raknesatt == "-":
        print(tal1 - tal2)
    elif raknesatt == "*":
        print(tal1 * tal2)
    elif raknesatt == "/":
        if tal2 == 0:
            print("Fel: Kan inte dividera med noll.")
        else:
            print(tal1 / tal2)
    else:
        print("Ogiltigt räknesätt")
        print("Klar med varvet")
    val = input("Tryck Enter för att räkna mer eller q för att avsluta: ")