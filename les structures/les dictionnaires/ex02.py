# les dictionnaires/ex02.py
equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}
# 1. Afficher tous les équipements
print("Tous les équipements :", equipements)
# 2. Afficher l'état de IRM001
print("État de IRM001 :", equipements["IRM001"])
# 3. Ajouter DEF001
equipements["DEF001"] = "Fonctionnel"
# 4. Modifier ECH001
equipements["ECH001"] = "En maintenance"
# 5. Supprimer SCN001
del equipements["SCN001"]
print("Après modifications :", equipements)
# 6. Afficher uniquement les équipements fonctionnels
print("Équipements fonctionnels :")
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print("  -", code)
# 7. Compter le nombre total d'équipements
print("Nombre total d'équipements :", len(equipements))
# 8. Compter le nombre d'équipements fonctionnels
nb_fonc = sum(1 for etat in equipements.values() if etat == "Fonctionnel")
print("Nombre fonctionnels d'équipements :", nb_fonc)