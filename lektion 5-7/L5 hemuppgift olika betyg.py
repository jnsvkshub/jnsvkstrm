poäng = float(input("Ange dina poäng: "))
if poäng < 0 or poäng > 100:
    print("Ogiltig poäng. Vänligen ange ett värde mellan 0 och 100.")  
if poäng >= 0 and poäng < 50:
    print("Ej godkänt")
elif poäng >= 50 and poäng < 60:
    print("Ditt betyg är: E")
elif poäng >= 60 and poäng < 70:
    print("Ditt betyg är: D")
elif poäng >= 70 and poäng < 80:
    print("Ditt betyg är: C")
elif poäng >= 80 and poäng < 90:
    print("Ditt betyg är: B")
elif poäng >= 90 and poäng <= 100:
    print("Ditt betyg är: A")