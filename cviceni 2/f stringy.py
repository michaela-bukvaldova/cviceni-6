# name = "Jan"
# age = 25
#
# # Starý způsob:
# message = "Ahoj, jmenuji se " + name + " a je mi " + str(age) + " let."
#
# # F-string:
# message = f"Ahoj, jmenuji se {name} a je mi {age} let."
# print(message)  # "Ahoj, jmenuji se Jan a je mi 25 let."

# Vytvoř program pro výpočet BMI s pěkným výstupem
# name = input("Jméno: ")
# weight = float(input("Váha (kg): "))
# height = float(input("Výška (m): "))
#
# bmi = weight / (height ** 2)
#
# print(f"Pacient: {name.title()}")
# print(f"Váha: {weight:.1f} kg")
# print(f"Výška: {height:.2f} m")
# print(f"BMI: {bmi:.2f}")
#
# # Vyhodnocení
# if bmi < 18.5:
#     category = "podváha"
# elif bmi < 25:
#     category = "normální váha"
# elif bmi < 30:
#     category = "nadváha"
# else:
#     category = "obezita"
#
# print(f"Kategorie: {category}")

# ukol: MAP

systolic = float(input("zadej systolický tlak:"))
diastolic = float(input("zadej diastolický tlak:"))
MAP = (systolic + 2*diastolic/3)
print(f"{MAP: .2f} mmHg")
