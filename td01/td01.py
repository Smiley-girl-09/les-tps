# exercice 1
print("==========exercice 01 du td 01==========")
print("Bienvenue à l'ENTA LAAYOUNE!")


# exercice 2
print("==========exercice 02 du td 01==========")
age = int(input("Quel est votre âge? "))
print("Vous avez", age, "ans.")


# exercice 3
print("==========exercice 03 du td 01==========")
a = int(input("Entrez un nombre: "))
print("la valeur de a est:", a)
b = a
print("la valeur de b est:", b, "et de a est:", a)


# exercice 4
print("==========exercice 04 du td 01==========")
n = int(input("Entrez un nombre: "))
print("la valeur que vous avez saisie est:", n)


# exercice 5
print("==========exercice 05 du td 01==========")
ville = input("Entrez le nom de votre ville: ")
print("Vous habitez à", ville)


# exercice 6
print("==========exercice 06 du td 01==========")
prenom = input("Entrez votre prénom: ")
nom = input("Entrez votre nom: ")
age = int(input("Entrez votre âge: "))
print("Je m'appelle", prenom, nom, "et j'ai", age, "ans.")


# exercice 7
print("==========exercice 07 du td 01==========")
a = int(input("Entrez un nombre: "))
b = int(input("Entrez un autre nombre: "))
c = a
a = b
b = c
print("Apres la permutation, la valeur de a est:", a, "et la valeur de b est:", b)


# exercice 8
print("==========exercice 08 du td 01==========")
# Lecture des deux nombres entiers
x = int(input("Saisir le premier nombre entier (x) : "))
y = int(input("Saisir le deuxième nombre entier (y) : "))

# Calculs et affichages de base
print("La somme de x et y est :", x + y)
print("La différence de x et y est :", x - y)
print("Le produit de x et y est :", x * y)

# Vérification pour éviter la division par zéro
if y != 0:
    print("Le quotient de x par y est :", x / y)
    print("Le reste de la division entière de x par y est :", x % y)
else:
    print("Erreur : La division par zéro est impossible.")


# exercice 9
print("==========exercice 09 du td 01==========")
# Demander la distance en kilomètres
distance_km = float(input("Saisir une distance en kilomètres : "))

# Conversion en mètres
distance_m = distance_km * 1000

# Affichage du résultat
print("La distance en mètres est :", distance_m)


#exercice 10
print("==========exercice 10 du td 01==========")
# Demander la température en degrés Celsius
temperature_celsius = float(input("Saisir une température en degrés Celsius : "))
# Conversion en degrés Fahrenheit
temperature_fahrenheit = (temperature_celsius * 9/5) + 32
# Affichage du résultat
print("La température en degrés Fahrenheit est :", temperature_fahrenheit)


#exercice 11
print("==========exercice 11 du td 01==========")
longueur=float(input("saisir la longueur du rectangle:"))
largeur=float(input("saisir la largeur du rectangle:"))
aire=longueur*largeur
print("l'aire du rectangle est:", aire)
perimetre=(longueur+largeur)*2
print("le perimetre du rectangle est:", perimetre)


# exercice 12
print("==========exercice 12 du td 01==========")
# Demander a l'utilisateur de saisire 4 nombres
n1 = float(input("Saisir le premier nombre : "))
n2 = float(input("Saisir le deuxième nombre : "))
n3 = float(input("Saisir le troisième nombre : "))
n4 = float(input("Saisir le quatrième nombre : "))
# Calculer  la moyenne
moyenne = (n1 + n2 + n3 + n4) / 4
# Afficher le résultat
print("La moyenne des quatre nombres est :", moyenne)


# exercice 13
print("==========exercice 13 du td 01==========")
# Demander à l'utilisateur de saisir la quantité et le prix unitaire
quantite = float(input("Saisir la quantité : "))
prix_unitaire = float(input("Saisir le prix unitaire : "))
# Calculer le prix total, la réduction et le prix final
prix_total = quantite * prix_unitaire
reduction = 0.15 * prix_total  # 15% de réduction
prix_final = prix_total - reduction
# Afficher les résultats
print("Le prix total avant la réduction est :", prix_total)
print("Le montant de la réduction est :", reduction)
print("Le prix final est :", prix_final)


# exercice 14
print("==========exercice 14 du td 01==========")
# 1. Demander les informations à l'utilisateur
montant_mad = float(input("Entrez le montant en dirhams marocains (MAD) : "))
taux_change = float(input("Entrez le taux de conversion (MAD -> EUR) : "))
# 2. Convertir le montant en euros
montant_eur = montant_mad * taux_change
# 3. Afficher le résultat
print(f"Le montant converti en euros est : {montant_eur} EUR")