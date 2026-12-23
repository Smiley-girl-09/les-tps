n = int(input("Entrez un entier positif : "))
somme_diviseurs = 0

for i in range(1, n):
    if n % i == 0:
        somme_diviseurs += i

if somme_diviseurs == n and n > 0:
    print(f"{n} est un nombre parfait.")
else:
    print(f"{n} n'est pas un nombre parfait.")