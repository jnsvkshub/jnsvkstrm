def plus(x, y, v, f):
    svaret = x + y - v + f
    return(svaret)

x = int(input("Skriv in en siffra: "))
y = int(input("Skriv in en andra siffra: "))
v = int(input("Skriv in ännu en siffra: "))
f = int(input("Skriv in en sista siffra: "))

print(plus(x, y, v, f))