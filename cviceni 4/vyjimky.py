weight_text = input("Zadej váhu pacienta (kg): ")
dose_per_kg = 5  # mg/kg

try:
    weight = float(weight_text)
    dose = weight * dose_per_kg
    print(f"Dávka léku: {dose} mg")
except ValueError:
    print("Chyba: Zadej prosím platné číslo.")


# nedelat
# weight_text = input("Zadej váhu pacienta (kg): ")
# dose_per_kg = 5
#
# try:
#     weight = float(weight_text)
#     dose = weight * dose_per_kg
#     print(f"Dávka: {dose} mg")
# except:
#     pass