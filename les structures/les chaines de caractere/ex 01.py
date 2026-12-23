# les chaines de caractere/ex 01.py
identifiant = "  p001-2026  "
# 1. Afficher la chaîne initiale
print("Chaîne initiale :", repr(identifiant))
# 2. Supprimer les espaces au début et à la fin
identifiant = identifiant.strip()
print("Après suppression des espaces :", repr(identifiant))

# 3. Convertir la chaîne en majuscules
identifiant = identifiant.upper()
print("Après conversion en majuscules :", repr(identifiant))

# 4. Remplacer le tiret par un underscore _
identifiant = identifiant.replace("-", "_")
print("Après remplacement du tiret par un underscore :", repr(identifiant))
# 5. Vérifier si la chaîne commence par "P001"
commence_par_p001 = identifiant.startswith("P001")
print("Vérification : Commence par 'P001' :", commence_par_p001)
# 6. Vérifier si la chaîne contient "2026"
contient_2026 = "2026" in identifiant
print("Vérification : Contient '2026' :", contient_2026)
# 7. Afficher le résultat final
print("Résultat final :", identifiant)