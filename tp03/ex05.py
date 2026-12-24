N=int(input("entrez un entier N: "))
print(f"table de multiplication de {N}:")
for i in range(1,11):
    resultat=N*i
    print(f"{N} x {i} = {resultat}")