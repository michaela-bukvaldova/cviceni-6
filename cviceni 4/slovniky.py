# # Prázdný slovník
# patient = {}
#
# # Přidávání hodnot do prázdného slovníku
# patient["name"] = "Jan Novák"
# patient["age"] = 45
# patient["diagnosis"] = "Diabetes"
#
# print(patient)
# # {'name': 'Jan Novák', 'age': 45, 'diagnosis': 'Diabetes'}
#
# # Nebo rovnou s hodnotami
# lab_results = {
#     "hemoglobin": 14.5,
#     "leukocytes": 8.2,
#     "thrombocytes": 250
# }
# print(lab_results)

lab_results = {
    "hemoglobin": 14.5,
    "leukocytes": 8.2,
    "thrombocytes": 250
}

# Nebezpečné - chyba, pokud klíč neexistuje
# crp = lab_results["CRP"] # KeyError!

# Bezpečné s kontrolou klíče
if "CRP" in lab_results:
    crp = lab_results["CRP"]
else:
    crp = "Nevyšetřeno"
print(f"CRP: {crp}") # "CRP: Nevyšetřeno"

# Kontrola všech běžných hodnot
values_to_check = ["hemoglobin", "leukocytes", "CRP", "glucose"]

for value_name in values_to_check:
    if value_name in lab_results:
        result = lab_results[value_name]
    else:
        result = "Nevyšetřeno"
    print(f"{value_name}: {result}")
