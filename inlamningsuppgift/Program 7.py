dagar = 7
timmar = 24
minuter = 60
sekunder = 60

# sekunder på ett dygn
sekunder_dygn = timmar * minuter * sekunder
# sekunder på en vecka
svar = sekunder_dygn * dagar

print("På en vecka går det", svar, "sekunder.")