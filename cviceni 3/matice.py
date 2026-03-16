# Matice 3×3
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Projdi všechny prvky
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()  # Nový řádek po každém řádku matrix