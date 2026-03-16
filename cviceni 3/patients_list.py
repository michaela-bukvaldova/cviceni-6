patients = []
patients.append("Jan Novák")
new_patients = ["Marie Svobodová", "Petr Dvořák", "Anna Černá", "Tomáš Novotný"]
patients.extend(new_patients)
print(patients)
first = patients.pop(0)
print(first)
print(patients)
patients.remove("Petr Dvořák")
patients.insert(0, "Karel Urgentní")
print(patients)
abeceda = patients.sort()
print(patients)