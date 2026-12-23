# les chaines de caractere/ex 03.py

# Demander à l'utilisateur de saisir une phrase
phrase = input("Veuillez saisir une phrase relative au domaine biomédical : ")
# 1. Afficher la phrase en majuscules
print("En majuscules :", phrase.upper())
# 2. Afficher la phrase en minuscules
print("En minuscules :", phrase.lower())
# 3. Compter le nombre de caractères (espaces inclus)
nb_caracteres = len(phrase)
print("Nombre de caractères :", nb_caracteres)
# 4. Compter le nombre de mots
mots = phrase.split()
nb_mots = len(mots)
print("Nombre de mots :", nb_mots)
# 5. Compter le nombre de voyelles
voyelles = "aeiouyAEIOUY"
nb_voyelles = 0
for lettre in phrase:
    if lettre in voyelles:
        nb_voyelles += 1
print("Nombre de voyelles :", nb_voyelles)

# 6. Afficher les mots separement
for mot in mots:
    print("les mots separement: ", mot)
# 7. Afficher le mot le plus long
if nb_mots > 0:
    mot_plus_long = max(mots, key=len)
    print("Le mot le plus long :", mot_plus_long)
else:
    print("Aucun mot saisi.")