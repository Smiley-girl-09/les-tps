# DEMANDER A L'UTILISATEUR DE SAISIR LA QUANTITE D'ADN ET LE VOLUME
quantite = float(input("Entrez la quantite d'ADN (en ng): "))
volume = float(input("Entrez le volume de la solution (en µL): "))
# declaration et calcule de la concentration
concentration = quantite / volume
# afficher le resultat
print("La concentration de l'ADN est de", concentration, "ng/µL")