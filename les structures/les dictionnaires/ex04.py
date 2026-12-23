# les dictionnaires/ex04.py
patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}
# 1. Afficher les informations de tous les patients
print("Liste de tous les patients:")
for id_patient, infos in patients.items():
    print(f"ID: {id_patient} -> Nom: {infos['nom']}, Âge: {infos['age']}, Température: {infos['temperature']}°C")
# 2. Afficher le nom du patient "P002"
print("\nNom du patient P002:")
print(patients["P002"]["nom"])
# 3. Afficher la température du patient "P003"
print("\nTempérature du patient P003:")
print(patients["P003"]["temperature"])
# 4. Ajouter un quatrième patient
patients["P004"] = {"nom": "Khadija", "age": 28, "temperature": 36.9}
print("\nAprès ajout de P004:")
print(patients["P004"])
# 5. Modifier l'âge du patient "P001"
patients["P001"]["age"] = 26
print("\nNouvel âge de P001:")
print(patients["P001"]["age"])
# 6. Calculer la température moyenne des patients
somme_temp = 0
for infos in patients.values():
    somme_temp += infos["temperature"]

moyenne_temp = somme_temp / len(patients)
print(f"\nTempérature moyenne est: ", end="")
print(f"{moyenne_temp:.2f} °C")
# 7. Afficher les patients dont la température enregistrée est supérieure à 37.0
print("\nPatients avec température > 37.0°C ---")
for id_patient, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(f"{infos['nom']} ({id_patient}) : {infos['temperature']}°C")
# 8. Afficher le nombre total de patients
print("\nNombre total de patients est:", len(patients))