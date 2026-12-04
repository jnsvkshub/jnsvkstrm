pris = float(input("Vad kostar varan? "))
antal = int(input("Hur många vill du köpa? "))
pengar = round(pris * antal, 2)
print("Det kostar", pengar,"kr sammanlagt")