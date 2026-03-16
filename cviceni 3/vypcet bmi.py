# # BEZ funkce - opakování kódu
# weight_1 = 75
# height_1 = 1.80
# bmi_1 = weight_1 / (height_1 ** 2)
# print(f"BMI pacienta 1: {bmi_1:.1f}")
#
# weight_2 = 68
# height_2 = 1.65
# bmi_2 = weight_2 / (height_2 ** 2)
# print(f"BMI pacienta 2: {bmi_2:.1f}")
#
# # S FUNKCÍ - elegantní řešení
# def calculate_bmi(weight, height):
#     """Vypočítá BMI (Body Mass Index)."""
#     return weight / (height ** 2)
#
# bmi_1 = calculate_bmi(75, 1.80)
# bmi_2 = calculate_bmi(68, 1.65)
# print(f"BMI pacienta 1: {bmi_1:.1f}")
# print(f"BMI pacienta 2: {bmi_2:.1f}")

def calculate_bmi(weight, height):
    """Vypočítá hodnotu BMI (Body Mass Index) z hmotnosti a výšky.

    Args:
        weight (float): Hmotnost v kilogramech.
        height (float): Výška v metrech.

    Returns:
        float: Vypočítaná hodnota BMI.
    """
    bmi = weight / (height ** 2)
    return bmi

# Použití
patient_bmi = calculate_bmi(75, 1.80)
print(f"BMI: {patient_bmi:.1f}")  # BMI: 23.1