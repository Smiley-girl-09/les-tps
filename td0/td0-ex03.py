# Lire les nombres de bases A, T, G et C à partir de l'utilisateur
A =int(input("Entrez le nombre de bases A: "))
T =int(input("Entrez le nombre de bases T: ")) 
G =int(input("Entrez le nombre de bases G: "))
C =int(input("Entrez le nombre de bases C: "))
# Calculer le pourcentage de GC
gc = (G + C) / (A + T + G + C) * 100
# Afficher le résultat
print("Le pourcentage de GC est de", gc, "%")