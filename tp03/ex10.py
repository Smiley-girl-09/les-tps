n_str = input("Entrez un entier positif : ")
somme_factorielles = 0
for chiffre_char in n_str:
    chiffre = int(chiffre_char)
    fact = 1
    for i in range(1, chiffre + 1):
        fact *= i
    somme_factorielles += fact
if somme_factorielles == int(n_str):
    print(n_str, "est un nombre fort.")

else:
    print(n_str, "n'est pas un nombre fort.")