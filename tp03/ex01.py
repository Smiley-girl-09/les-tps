N=int(input("entrez un entier strictement positif: "))
while N<=0:
    print("ERREUR: l'entier doit être strictement positif!")
    N=int(input("entrez un entier strictement positif: "))
s=0
for i in range(1,N+1):
    s+=1/i
print("La somme des entiers de 1 à", N, "est:", s)