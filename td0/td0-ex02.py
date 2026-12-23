# demande a l'utilisateur de saisir le nombre de base A, T, G et C
A = int(input("Entrez le nombre de bases A: "))
T = int(input("Entrez le nombre de bases T: "))
G = int(input("Entrez le nombre de bases G: "))
C = int(input("Entrez le nombre de bases C: "))
# calcule  la masse molaire totale de la sequence
masse_molaire = (A * 313) + (T * 304) + (G * 329) + (C * 289)
# afficher le resultat
print("La masse molaire totale de la sequence est de", masse_molaire, "g/mol")