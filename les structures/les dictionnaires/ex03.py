# les dictionnaires/ex03.py
constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}
# 1. Afficher toutes les constantes
print("Toutes les constantes :", constantes)
# 2. Afficher la température
print("Température :", constantes["temperature"])
# 3. Modifier la fréquence cardiaque à 82
constantes["frequence_cardiaque"] = 82
print("Nouvelle fréquence cardiaque :", constantes["frequence_cardiaque"])
# 4. Ajouter une nouvelle constante
constantes["pression_arterielle"] = 120
print("Nouvelle pression artérielle :", constantes["pression_arterielle"])
# 5. Afficher toutes les clés et leurs valeurs
print("Liste des constantes :")
for cle, valeur in constantes.items():
    print(f"   - {cle} : {valeur}")
# 6. Calculer la moyenne des valeurs numériques
moyenne = sum(constantes.values()) / len(constantes)
print("Moyenne des constantes :", moyenne)
# 7. Créer une liste contenant uniquement les noms des constantes
noms_constantes = list(constantes.keys())
print("Noms des constantes :", noms_constantes)