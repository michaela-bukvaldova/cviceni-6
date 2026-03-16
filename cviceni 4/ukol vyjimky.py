number_text = "12x"
try:
    number = int(number_text)
    nasobek = number * 2
    print(f"nasobek je: {nasobek}")
except ValueError:
    print(f"neplatné číslo")