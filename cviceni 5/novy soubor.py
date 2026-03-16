# with open("data/lab_notes.txt", "r") as file:
#     text = file.read()
# print(text)
# shift + prave tlacitko na soubor - copy as path
from pathlib import Path

file_path = Path("data") / "patients.txt"

print(file_path)

from pathlib import Path

for csv_path in Path("data").glob("dodavatel_*.csv"):
    print(csv_path.name)