# Tabulka pacientů
patients = [
    ["Jan Novák", 45, 36.5],      # Index 0
    ["Marie Svobodová", 32, 37.2], # Index 1
    ["Petr Dvořák", 28, 38.1]      # Index 2
]

# Přístup k celému řádku
print(patients[0])  # ['Jan Novák', 45, 36.5]

# Přístup ke konkrétnímu prvku
print(patients[0][0])  # Jan Novák (první pacient, jméno)
print(patients[0][1])  # 45 (první pacient, věk)
print(patients[0][2])  # 36.5 (první pacient, temperature)

print(patients[1][0])  # Marie Svobodová (druhý pacient, jméno)
print(patients[2][2])  # 38.1 (třetí pacient, temperature)