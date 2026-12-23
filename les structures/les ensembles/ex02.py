# les ensembles/ex02.py
ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
# 1. convertir la liste en ensemble
ID_set = set(ID)
# 2. afficher les identifiants uniques
print("Identifiants uniques:", ID_set)
# 3. determiner le nombre d'identifiants uniques
nombre_identifiants_uniques = len(ID_set)
print("Nombre d'identifiants uniques:", nombre_identifiants_uniques)
# 4. comparer le nombre d'elements de la liste avec celui de l'ensemble
nombre_elements_liste = len(ID)
print("Nombre d'éléments dans la liste:", nombre_elements_liste)
if nombre_elements_liste > nombre_identifiants_uniques:
    print("La liste contient des doublons.")
# 5. identifier les identifiants apparaissant plusieurs fois
doublons = []
for identifiant in ID_set:
    if ID.count(identifiant) > 1:
        doublons.append(identifiant)
print("Identifiants apparaissant plusieurs fois:", doublons)
