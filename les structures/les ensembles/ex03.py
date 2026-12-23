# les ensembles/ex03.py
groupe_A = {"Python", "C", "SQL", "Git"} 
groupe_B = {"Python", "Java", "SQL", "Linux"} 
# 1. afficher les competences communes
competences_communes = groupe_A.intersection(groupe_B)
print("les competences communes des deux groupes sont: ", competences_communes)
# 2. afficher les competences propres au groupe A
competences_propres_A = groupe_A.difference(groupe_B)
print("Les competences propres au groupe A est:", competences_propres_A)
# 3. afficher les competences propres au groupe B
competences_propres_B = groupe_B.difference(groupe_A)
print("Les competences propres au groupe B est:", competences_propres_B)
# 4. afficher toutes les competences disponibles
toutes_competences = groupe_A.union(groupe_B)
print("toutes les competences disponibles sont:", toutes_competences)
# 5. verifier si le groupe A possede toutes les competences du groupe B
inclus_groupe = groupe_A.issuperset(groupe_B)
print("est ce que le groupe A possede toutes le competences du groupe B?", inclus_groupe)