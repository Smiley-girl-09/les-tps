# les listes/ex01.py
temperature = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
# 1.afficher la temperature
print("la liste initiale:", temperature)
# 2.afficher la premiere et la derniere temperature
print("la premiere temperature:",temperature[0], " et la derniere temperature:", temperature[5])
# 3.afficher la temperature enregistree a la troisieme heure
print("la temperature enregistree a la troisieme heure est:", temperature[2])
# 4.ajouter une nouvelle temperature
temperature.append(37.2)
# 5.modifier la deuxieme temperature
temperature[1]=37.0
# 6. supprimer la temperature
temperature.remove(38.2)
# 7. afficher le nombre de temperature enregistrees
print("7.le nombre de temperature enregistrees est: ", len(temperature))
# 8.calculer la temperature moyenne
moyenne= sum(temperature)/len(temperature)
print(f"la temperature moyenne est: {moyenne:.2f}")
# 9. afficher la temperature maximale et minimale
print("la temperature maximale est:", max(temperature), " et la valeur minimale est:", min(temperature))
# 10. afficher la liste des temperatures superieures a 37.5
superieures = [temperature for temperature in temperature if temperature > 37.5]
print("la liste des temperatures superieures a 37.5 est:", superieures)