# patient = {"name": "Jan", "age": 45, "diagnosis": "Diabetes"}
#
# # Varianta 1: Přes klíče (výchozí chování)
# for key in patient:
#     print(key)
#
# # Varianta 2: Explicitně pomocí .keys()
# for key in patient.keys():
#     print(key)

lab_results = {
    "hemoglobin": 14.5,
    "leukocytes": 8.2,
    "thrombocytes": 250,
    "CRP": 12.5
}

# Referenční rozsahy
reference = {
    "hemoglobin": (13.0, 17.0),
    "leukocytes": (4.0, 10.0),
    "thrombocytes": (150, 400),
    "CRP": (0, 5)
}

print("=== LABORATORNÍ VÝSLEDKY ===")
for parameter, value in lab_results.items():
    min_norm, max_norm = reference[parameter]

    if min_norm <= value <= max_norm:
        status = "V normě"
    else:
        status = "Mimo normu!"

    print(f"{parameter}: {value} ({min_norm}-{max_norm}) {status}")