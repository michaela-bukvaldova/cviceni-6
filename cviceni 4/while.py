# # Čekáme na správný vstup od uživatele
# # Kolikrát se zeptáme? Nevíme - záleží na uživateli!
# age = -1 # Neplatná hodnota pro start
#
# while age < 0 or age > 120:
#     age_str = input("Zadej věk (0-120): ")
#     try:
#         age = int(age_str)
#     except ValueError:
#         print("Zadej prosím celé číslo.")
#         continue
#
# print(f"Věk {age} přijat")

counter = 5

while counter > 0:
    print(f"Odpočet: {counter}")
    counter -= 1 # Důležité! Snížíme counter

print("Start!")