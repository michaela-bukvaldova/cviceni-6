def basic_stats(values):
    return min(values), max(values), round(sum(values) / len(values), 2)

tuple_hodnot = basic_stats([1200, 980, 1430, 1600, 890])
print(tuple_hodnot)

min_v, max_v, avg_v = tuple_hodnot
print(tuple_hodnot)
min_v, max_v, avg_v = basic_stats([1200, 980, 1430, 1600, 890])
print(min_v, max_v, avg_v)

avg_only = basic_stats([1200, 980, 1430, 1600, 890])[2]
print(avg_only)