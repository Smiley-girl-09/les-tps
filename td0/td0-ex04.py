# Demander à l'utilisateur de saisir la durée de l'expérience en minutes
duree = int(input("Entrez la durée de l'expérience en minutes: "))
# convertir la durée en heures et minutes
heures = duree // 60
minutes = duree % 60
# afficher le résultat
print("La durée de l'expérience est de", heures, "heures et", minutes, "minutes.")