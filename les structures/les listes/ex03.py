# les listes/ex03.py
equip = ["ECG", "IRM", "Scanner", "Echographe", "Moniteur multiparametrique"]
# 1. afficher tous les equipements
print("la liste des equipements est:", equip)
# 2. ajouter un nouvel equiment
equip.append("Defibrillateur")
# 3. supprimer un equipement
equip.remove("Scanner")
# 4. verifier si un equipement existe dans la liste
if "ECG" in equip:
    print("l'equipement ECG existe dans la liste.")
# 5. afficher les equipements dont le nom contient plus de 8 caracteres
longs_noms = [equipement for equipement in equip if len(equipement) > 8]
print("les equipements dont le nom contient plus de 8 characteres sont:", longs_noms)
# 6. afficher le nombre total d'equipements
print("le nombre total d'equipements est:", len(equip))
# 7. copier la liste dans une nouvelle liste
equip_copie = equip.copy()
print("la copie de la liste des equipements est:", equip_copie)
# 8. afficher les deux listes
print("la liste originale des equipements est:", equip)
print("la copie de la liste des equipements est:", equip_copie)
