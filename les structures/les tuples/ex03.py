# Exercice 3 : Manipulation des tuples
appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)
# 1. comparer les deux tuples
if appareil_1 == appareil_2:
    print("Les deux appareils ont les mêmes mesures.")
else:
    print("Les deux appareils ont des mesures différentes.")
# 2. creer un troisieme tuple contenant toutes les mesures
appareil_3 = appareil_1 + appareil_2
print("Mesures combinées des deux appareils:", appareil_3)
# 3. afficher les mesures de l'appareil 1 et de l'appareil 2 separement
print("Mesures de l'appareil 1:", appareil_1)
print("Mesures de l'appareil 2:", appareil_2)
# 4. calculer la moyenne des mesures de chaque appareil
moyenne_appareil_1 = sum(appareil_1) / len(appareil_1)
moyenne_appareil_2 = sum(appareil_2) / len(appareil_2)
print("Moyenne des mesures de l'appareil 1:", moyenne_appareil_1)
print("Moyenne des mesures de l'appareil 2:", moyenne_appareil_2)
# 5. determiner quel appareil possede la moyenne la plus elevee
if moyenne_appareil_1 > moyenne_appareil_2:
    print("L'appareil 1 a la moyenne la plus élevée.")
elif moyenne_appareil_1 < moyenne_appareil_2:
    print("L'appareil 2 a la moyenne la plus élevée.")
else:
    print("Les deux appareils ont la même moyenne.")
