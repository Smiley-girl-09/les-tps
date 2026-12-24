chaine = input("entrez une chaine de caractere:")
search_char = input("entrez un caractere a rechercher:")
compteur = 0
for caractere in chaine:
    if caractere == search_char:
        compteur += 1
print(f"Le caractère '{search_char}' apparaît {compteur} fois dans la chaîne '{chaine}'.")