# les dictionnaires/ex01.py
patient = {
    "id": "P001",
    "Nom": "Ahmed",
    "Age": 25,
    "Taille": 1.75,
    "Poids": 70.5,
    "Groupe sanguin": "O+"
}
# 1. Afficher le dictionnaire complet
print("1. Dictionnaire complet :", patient)
# 2. Afficher le nom du patient
print("2. Nom :", patient["Nom"])
# 3. Afficher son age
print("3. Age :", patient["Age"])
# 4. Afficher son groupe sanguin
print("4. Groupe sanguin :", patient["Groupe sanguin"])
# 5. Modifier son poids a 72.0
patient["poids"] = 72.0
print("5. Nouveau poids :", patient["Poids"])
# 6. Ajouter une cle "sexe" avec la valeur "M"
patient["sexe"] = "M"
print("6. Apres ajout de 'sexe' :", patient)
# 7. Supprimer la cle "taille"
del patient["Taille"]
print("7. Apres suppression de 'taille' :", patient)
# 8. Afficher toutes les cles
print("8. Cles :", list(patient.keys()))
# 9. Afficher toutes les valeurs
print("9. Valeurs :", list(patient.values()))
# 10. Parcourir le dictionnaire avec une boucle for
print("10. Parcours du dictionnaire :")
for cle, valeur in patient.items():
    print(f"   - {cle} : {valeur}")