# Exercice 2 : Manipulation des tuples
resultat = ("ECG001", "Patient A", 78, "Normal") 
# 1. decomposition du tuple dans 4 variables
identite_patient, nom_patient, batement_cardiaque, etat_batement = resultat
# 2. afficher l'identifiant du patient, son nom, le battement cardiaque et l'état du battement
print("Identité du patient:", identite_patient)
print("Nom du patient:", nom_patient)
print("Bâtement cardiaque:", batement_cardiaque)
print("État du battement:", etat_batement)
# 3. echanger les valeurs des deux variables en utilisant l'affectation multiple
identite_patient, nom_patient = nom_patient, identite_patient
print("Identité du patient:", identite_patient)
print("Nom du patient:", nom_patient)
# 4. creer un nouveau tuple contenant l'identifiant, la frequence et l'état du battement cardiaque
nouveau_tuple = (identite_patient, batement_cardiaque, etat_batement)
print("Nouveau tuple:", nouveau_tuple)
# 5. concatenation du nouveau tuple avec yn autre tuple contenant la date de mesure
date_mesure = ("2022-06-03",)
tuple_final = nouveau_tuple + date_mesure
print("Tuple final:", tuple_final)
