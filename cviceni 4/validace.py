while True:
    age_str = input("Zadej věk (0-120): ")

    # Kontrola 1: Je to celé číslo?
    try:
        age = int(age_str)
    except ValueError:
        print("Zadej prosím celé číslo!")
        continue # Zkus znovu

    # Kontrola 2: Je v rozsahu?
    if age < 0 or age > 120:
        print("Věk musí být mezi 0 a 120!")
        continue # Zkus znovu

    # Všechno OK - ukončíme cyklus
    print(f"Věk {age} přijat")
    break

# Teď můžeme bezpečně používat age
print(f"Za 10 let ti bude {age + 10}")