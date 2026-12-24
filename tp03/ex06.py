ch=input("entrez une chaine de caractere:")
ch_inverse=""
for i in range(len(ch)):
    ch_inverse+=ch[len(ch)-1-i]
print(f"la chaine inverse de {ch} est: {ch_inverse}")