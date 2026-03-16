def greet_patient(name):
    print(f"Dobrý den, pane/paní {name}")
greet_patient("Jan Novák")
def has_fever(temp):
    if temp > 38:
        is_fever = True
    else:
        is_fever = False
    return is_fever
print(has_fever(39))

def celsius_to_fahrenheit(temp):
    temp_f = int(temp) * (9/5) + 32
    temp_f = celsius_to_fahrenheit()
    return temp_f
print(temp_f(39))
