chaine=input("entrez une chaine de caractere:")
chaine_unique=""
for caractere in chaine:
    if caractere not in chaine_unique:
        chaine_unique = chaine_unique + caractere
print(f"la chaine avec les caracteres uniques de {chaine} est: {chaine_unique}")