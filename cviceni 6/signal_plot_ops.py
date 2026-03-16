import matplotlib.pyplot as plt

path = "ekg_signal.txt"

signal = []
with open(path, "r") as file:
    for line in file:
        signal.append(float(line))

plt.plot(signal)
plt.show()

