N=int(input("entrez un entier: "))
somme_diviseurs=0
for i in range(1,N):
    if N%i==0:
        somme_diviseurs+=i
if somme_diviseurs==N and N>0:
    print(f"{N} est un nombre parfait")
else:
    print(f"{N} n'est pas un nombre parfait")