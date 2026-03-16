# Data: [jméno, teplota_den1, teplota_den2, teplota_den3]
temperature_log = [
        ["Jan Novák", 36.5, 36.7, 36.6],
        ["Marie Svobodová", 37.2, 38.1, 38.5],
        ["Petr Dvořák", 36.8, 36.9, 37.0]
]
for temp in temperature_log:
    name = temp[0]
    average = sum(temp[1, 2, 3]/3)
    print(average)
