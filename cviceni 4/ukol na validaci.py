
while True:
    birth_number = input(f"zadej rodné číslo:")
    if len(birth_number) > 10 or len(birth_number) < 10:
        print(f"rodne cislo musi obsahovat presne 10 znaku")