nombre=int(input("Entrez un nombre entier positif: "))
chiffres=str(nombre)
puissance=len(chiffres)
somme=0
for c in chiffres:
    somme+=int(c)**puissance
if somme==nombre:
    print(f"{nombre} est un nombre d'Armstrong.")
else:
    print(f"{nombre} n'est pas un nombre d'Armstrong.")