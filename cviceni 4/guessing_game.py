import random
hledane_cislo = print(random.randint(1, 20))
while True:
    cislo = int(input("hadej cislo (1, 20):"))
    if cislo > hledane_cislo:
        print(f"vyssi")
    elif cislo < hledane_cislo:
        print(f"nizsi")
    elif cislo == hledane_cislo:
        print(f"slayy")
        break
    