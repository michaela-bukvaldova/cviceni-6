text = "Python is great!"
vowel_count = 0
consonant_count = 0

for char in text:
    if char.isalpha():  # Pouze písmena
        if char.lower() in "aeiou":
            vowel_count += 1
        else:
            consonant_count += 1

print(f"Samohlásky: {vowel_count}")
print(f"Souhlásky: {consonant_count}")