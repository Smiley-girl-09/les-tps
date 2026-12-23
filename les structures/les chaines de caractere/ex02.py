# les chaines de caractere/ex 02.py
rapport = """Patient : Ahmed
Examen : ECG
Fréquence cardiaque : 78
Résultat : Normal"""
# 1. Afficher le rapport complet
print("Rapport complet:")
print(rapport)
# 2. Compter le nombre de caractères
nb_caracteres = len(rapport)
print("\nNombre de caractères dans le rapport:")
print(nb_caracteres)
# 3. Compter le nombre de fois où le mot "ECG" apparaît
nb_ecg = rapport.count("ECG")
print("\nOccurrences de 'ECG':", nb_ecg)
# 4. Vérifier si le rapport contient le mot "Normal"
contient_normal = "Normal" in rapport
print("\nLe rapport contient 'Normal' ?")
if contient_normal:
    print("Oui, le rapport contient 'Normal'.")
else:
    print("Non, le rapport ne contient pas 'Normal'.")
# 5. Remplacer "Normal" par "À vérifier" dans une nouvelle chaîne
nouveau_rapport = rapport.replace("Normal", "À vérifier")
print("\nNouveau rapport:", nouveau_rapport)
# 6. Séparer le rapport en lignes avec splitlines()
lignes = rapport.splitlines()
print("\nRapport séparé en lignes:", lignes)