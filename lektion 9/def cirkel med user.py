import math

def circleArea(radie):
    area = math.pi * pow(radie, 2)
    return area

r = float(input("Skriv en radie: "))
print(round(circleArea(r), 2), "kvadratmeter")