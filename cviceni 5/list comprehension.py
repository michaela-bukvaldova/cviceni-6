heart_rates = [58, 64, 72, 102]
rates_plus_one = []

for rate in heart_rates:
    rates_plus_one.append(rate + 1)

print(rates_plus_one)
# dela to to stejny
heart_rates = [58, 64, 72, 102]
rates_plus_one = [rate + 1 for rate in heart_rates]
print(rates_plus_one)

warning_rates = [rate for rate in heart_rates if rate < 60 or rate > 100]
print(warning_rates)
# =====
heart_rates = [58, 64, 72, 102, 98, 110, 76, 59]
warning_rates = []

for rate in heart_rates:
    if rate < 60 or rate > 100:
        warning_rates.append(rate)

print(warning_rates)