blood_pressure = [120, 125, 118, 130, 135, 128, 122]
maximum = max(blood_pressure)
minimum = min(blood_pressure)
print(maximum)
print(minimum)
count_nad130 = 0
for i in range(len(blood_pressure)):
    if blood_pressure[i] > 130:
        count_nad130 += 1
    print(f"nad 130: {count_nad130}")
