# risk_rows = [
#     ["id", "heart_rate", "spo2"],
#     ["P003", "105", "92"],
#     ["P005", "112", "91"],
# ]
#
# with open("data/risk_patients.csv", "w") as file:
#     for row in risk_rows:
#         file.write(",".join(row) + "\n")

import json

with open("data/limits.json", "r") as file:
    limits = json.load(file)

print(limits)
print(type(limits))