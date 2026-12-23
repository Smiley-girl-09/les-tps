# les listes/ex04.py
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
# 1. fusionner les deux listes
resultats_fusionner = patient_A + patient_B
print("la resultats fusionner est: ", resultats_fusionner)
# 2. calculer la moyenne des mesures des deux patients
moyenne_A = sum(patient_A)/len(patient_A)
moyenne_B = sum(patient_B)/len(patient_B)
print("la moyenne des mesures de poatient A est:", moyenne_A, " et la moyenne des mesures de patient B est:", moyenne_B)
# 3. trouver le valeur maximale
max_A = max(patient_A)
max_B = max(patient_B)
print("la valeur maximale de patient A est:", max_A, " et la valeur maximale de patient B est:", max_B)
# 4. trouver le valeur minimale
min_A = min(patient_A)
min_B = min(patient_B)
print("la valeur minimale de patient A est:", min_A, " et la valeur minimale de patient B est:", min_B)
# 5. afficher les mesures de patient A et patient B superieures a 37.5
superieures_A = [mesure for mesure in patient_A if mesure > 37.5]
superieures_B = [mesure for mesure in patient_B if mesure > 37.5]
print("les mesures de patient A superieures a 37.5 sont:", superieures_A)
print("les mesures de patient B superieures a 37.5 sont:", superieures_B)
# 6. creer une nouvelle liste contenant les mesures des deux patients tries par ordre croissant
resultats_fusionner.sort()
print("la liste des mesures des deux patients tries par ordre croissant est:", resultats_fusionner)
