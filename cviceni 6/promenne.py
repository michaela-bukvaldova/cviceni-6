def local_demo():
    value = "local"
    print("uvnitř funkce:", value)


local_demo()
# print(value)  # NameError: value mimo funkci neexistuje

DEFAULT_ROUND = 2


def round_value(value):
    return round(value, DEFAULT_ROUND)


print(round_value(12.3456))  # 12.35

return (
    has_outliers,
    outlier_count,
    min_value,
    max_value,
    avg_value,
    summary_line,
    scores,
)
# , na konec radku - snadneji se upravuje