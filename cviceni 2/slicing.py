# print("abcdefgh"[2:6])       # "cdef"
# print("abcdefgh"[::3])        # "adg"
# print("Python"[::-1])         # "nohtyP" (otočení)
# print("Programming"[1:10:2])  # "rgamn" (od 1 do 10, každý druhý)
#
# # Praktické použití - kontrola DNA sekvence
# dna = "ACGTTAGCTA"
# first_codon = dna[0:3]    # První kodon: "ACG"
# print(f"První kodon: {first_codon}")
#
# # Otočení řetězce (reverzní sekvence)
# reversed_dna = dna[::-1]
# print(f"Reverzní sekvence: {reversed_dna}")

rodne_cislo = input("zadej rodné číslo:")
rok = rodne_cislo[0:2]
mesic = rodne_cislo [2:4]
den = rodne_cislo[4:6]
print(f"datum narození: {den}.{mesic}.{rok}")