# kody_oddeleni = {"A", "B", "A", "C"}
# print(kody_oddeleni)  # {'A', 'B', 'C'} (pořadí se může lišit)
#
# if "A" in kody_oddeleni:
#    print("Oddělení A existuje")
alergie_pacient_a = {"penicilin", "latex", "pyl"}
alergie_pacient_b = {"latex", "orechy"}

sjednoceni = alergie_pacient_a | alergie_pacient_b   # všechny alergie
prunik = alergie_pacient_a & alergie_pacient_b       # společné alergie
rozdil = alergie_pacient_a - alergie_pacient_b       # jen u pacienta A

print(sjednoceni)
print(prunik)
print(rozdil)

# Stejné operace pomocí metod
sjednoceni_metoda = alergie_pacient_a.union(alergie_pacient_b)
prunik_metoda = alergie_pacient_a.intersection(alergie_pacient_b)
rozdil_metoda = alergie_pacient_a.difference(alergie_pacient_b)

print(sjednoceni_metoda)
print(prunik_metoda)
print(rozdil_metoda)