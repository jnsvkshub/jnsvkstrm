dagar = 365
timmar = 24
minuter = 60
sekunder = 60

# sekunder på ett dygn
sekunder_dygn = timmar * minuter * sekunder
# sekunder på ett år
sekunder_ar = sekunder_dygn * dagar
# sekunder på fem år
fem_ar = sekunder_ar * 5

barn = fem_ar // 7
print("Om en bäbis föds var sjunde sekund så ploppar det ut totalt", barn, "ungar på fem år.")