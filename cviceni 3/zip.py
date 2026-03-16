names = ["Jan", "Marie", "Petr"]
temperatures = [36.5, 37.2, 38.1]

# Projdi obě seznamy paralelně:
for name, temperature in zip(names, temperatures):
    print(f"{name}: {temperature}°C")
