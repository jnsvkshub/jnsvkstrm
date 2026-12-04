tal = [12, 7, 4, 9, 15, 20, 3, 8, 11, 6]

udda_tal = []

for nummer in tal:
    if nummer % 2 == 1:
        udda_tal.append(nummer)

print("Alla tal:", tal)
print("Udda tal:", udda_tal)