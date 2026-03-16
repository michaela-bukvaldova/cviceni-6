temperature = 36.8
if temperature >= 36.0 and temperature <= 37.0:
    print("normální teplota")
else:
    print ("teplota mimo normu")

temperatures = [36.6, 38.5, 37.2, 39.1, 36.9]
for temp in temperatures:
    if temp >= 38.0:
        print (f" horečka: {temp} °C")
    else:
        print (f" v normě: {temp}°C")


glucose_levels = [4.5, 6.2, 3.8, 5.1, 7.5, 4.9]
for level in glucose_levels:
    if level < 3.9:
        print(f"hypoglykémie {level} mmol/l")
    if level > 5.6:
        print(f"hyperglykémie {level} mmol/l")
    else:
        print(f"v normě: {level} mmol/l")