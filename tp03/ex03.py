nombre=int(input("entrez un entier: "))
n=abs(nombre)
compteur=0
if n==0:
    compteur=0
else:
    while n>0:
        n//=10
        compteur+=1
print(f"le nombre de chiffres dans {nombre} est: {compteur}")