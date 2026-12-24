chaine = input("Entrez une chaîne : ")

# 1. Nettoyer la chaîne : enlever les espaces et mettre en minuscules
chaine_nettoyee = chaine.replace(" ", "").lower()

# 2. Vérifier si la chaîne est égale à son inverse
if chaine_nettoyee == chaine_nettoyee[::-1]:
    print(f" « {chaine} » est un palindrome.")
else:
    print(f" « {chaine} » n'est pas un palindrome.")