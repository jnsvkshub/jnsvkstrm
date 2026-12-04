tal = [12, 7, 4, 9, 15, 20, 3, 8, 11, 6]

jamna_tal = []

for nummer in tal:
    if nummer % 2 == 0:
        jamna_tal.append(nummer)

print("Alla tal:", tal)
print("Jämna tal:", jamna_tal)