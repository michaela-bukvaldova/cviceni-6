# heart_rate = 120
# while heart_rate >= 60:
#     print(f"tep: {heart_rate} bpm")
# print(f"tep normalizován")

# counter = 0
#
# while counter < 10:
#     print(counter)
#
#     if counter == 5:
#         print("Našli jsme 5, končíme!")
#         break # Ukončí cyklus
#
#     counter += 1
#
# print("Konec") # Sem skočí po break

# heart_rate = 70
#
# while True: # Nekonečný cyklus - bezpečný díky break!
#     print(f"Tep: {heart_rate} bpm")
#
#     if heart_rate > 120:
#         print("TACHYKARDIE! Volám lékaře!")
#         break # Kritický stav - ukončíme monitoring
#
#     if heart_rate < 40:
#         print("BRADYKARDIE! Volám lékaře!")
#         break
#
#     # Simulace změny
#     heart_rate_str = input("Nový tep: ")
#     try:
#         heart_rate = int(heart_rate_str)
#     except ValueError:
#         print("Neplatný vstup, zadej celé číslo.")
#         continue
#
# print("Lékař převzal pacienta")

counter = 0

while counter < 5:
    counter += 1 # Důležité dát PŘED continue!

    if counter == 3:
        print("Přeskakuji 3")
        continue # Přeskočí zbytek, vrátí se na while

    print(f"Číslo: {counter}")

print("Konec")