# les listes/ex02.py
frequences = [72, 75, 80, 78, 85, 90, 76, 82]
# 1. afficher la liste initiale
print("la liste initiale:", frequences)
# 2.ajouter une nouvelle mesure
frequences.append(73)
# 3.trier la frequence par ordre croissant
frequences.sort()
print("la liste triee par ordre croissant:", frequences)
# 4. trier la frequence par ordre decroissant
frequences.sort(reverse=True)
print("la liste triee par ordre decroissant:", frequences)
# 5. Compter le nombre de mesures egales a 80
print("le nombre de mesures egales a 80 est:", frequences.count(80))
# 6. rechercher si la frequence 90 existe dans la liste
if 90 in frequences:
    print("la frequences 90 existe dans la liste")
# 7. Creer une nouvelle liste contenant uniquement les frequences superieures a 80
superieurs = [frequence for frequence in frequences if frequence > 80]
print("la liste des frequences superieures a 80 est:", superieurs)
# 8.calculer la moyenne des frequences
moyenne = sum(frequences)/len(frequences)
print(f"la moyenne des frequences est: {moyenne:.2f}")
