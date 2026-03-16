# word = "Python"
#
# # Vypíšeme znaky na pozicích 0, 2, 4
# for i in [0, 2, 4]:
#     print(f"Znak na indexu {i}: {word[i]}")
#
# # Nebo můžeme projít všechny indexy
# for i in range(len(word)):
#     print(f"Index {i}: {word[i]}")

# Vytvoř proměnnou school = "Hogwarts" a vypiš 4. znak (index 3)
school = "Hogwarts"
print(school[3])  # "w"

# Vypiš poslední znak pomocí záporného indexu
print(school[-1])  # "s"

# Napiš cyklus, který projde indexy 1, 3, 5, 7 a vypíše znaky na těchto pozicích
for i in [1, 3, 5, 7]:
    print(f"Index {i}: {school[i]}")