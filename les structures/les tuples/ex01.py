# Exercice 1 : Manipulation des tuples
patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
# 1. afficher le tuple
print(patient)
# 2. afficher l'identifiant du patient
print("Identifiant du patient:", patient[0])
# 3. afficher le nom du patient
print("Nom du patient:", patient[1])
# 4. afficher l'age du patient
print("Age du patient:", patient[2])
# 5. afficher la taille et le poids du patient
print("Taille du patient:", patient[3], "m")
print("Poids du patient:", patient[4], "kg")
# 6. afficher le nombre d'elements du tuple
print("Nombre d'elements du tuple:", len(patient))
# 7. verifier si le tuple contient le nom "Ahmed" du patient
if "Ahmed" in patient:
    print("Le tuple contient le nom 'Ahmed'.")
# 8. essayer de modifier l'age du patient
patient[2] = 26
# je constate que le tuple est immuable et ne peut pas être modifié.