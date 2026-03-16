# value = "123"
#
# print(type(value))              # <class 'str'>
# print(isinstance(value, str))   # True
# print(isinstance(value, int))   # False

# jmeno = input("Zadej své jméno: ")
# print(f"Ahoj, {jmeno}!")

# print("=== Registrace pacienta ===")
# name = input("Jméno: ")
# age = input("Věk: ")  # ⚠️ Vrací STRING, ne číslo!
# allergies = input("Alergie (oddělené čárkou): ")
#
# print(f"\nPacient: {name}")
# print(f"Věk: {age} let")
# print(f"Alergie: {allergies}")


# # Správně - převeď na int:
# age = int(input("Věk: "))
# print(age + 5)  # ✅ Funguje: 30

# ukol 1
fahrenheit_text = 88
fahrenheit = float(fahrenheit_text)
teplota = input(f"Zadej fahrenheit: F")
celsius = (fahrenheit - 32) * 5/9
print(f"{celsius}")