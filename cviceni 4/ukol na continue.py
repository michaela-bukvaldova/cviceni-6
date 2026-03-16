numbers = [4, 9, 5, 6, 8, 7, 2, 3]
is_ended_by_7 = False
for number in numbers:
    if (number % 3) == 0:
        continue
    elif number == 7:
        # print(f"ukonceno kvuli 7")
        is_ended_by_7 = True
        break
    print(number)
print(f"ukonceno kvuli 7? {is_ended_by_7}")
