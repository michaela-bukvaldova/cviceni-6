# prodeje = {"leden": 120, "unor": 95, "brezen": 140}
# for key, value in prodeje.items():
#     print(f"{key}: {value} ks")
patient = {"name": "Jan", "age": 45}
additional_data = {"diagnosis": "Diabetes", "blood_group": "AB+"}

patient.update(additional_data)
print(patient)
# {'name': 'Jan', 'age': 45, 'diagnosis': 'Diabetes', 'blood_group': 'AB+'}

# Pokud klíč už existuje, přepíše se
patient.update({"age": 46})
print(patient["age"]) # 46