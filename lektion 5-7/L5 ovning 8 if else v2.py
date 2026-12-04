vikt = float(input("Hur mycket väger patienten? ")) 
if vikt < 20:
    print("Patienten ska ha 500 mg per dag.")
elif vikt<= 40:
    print("Patienten ska ha 750 mg per dag.")
elif vikt <= 60:
    print("Patienten ska ha 1000 mg per dag.")
else:
    print("Patienten ska ha 150 000 mg per dag.")