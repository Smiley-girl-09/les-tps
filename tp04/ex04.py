ch= input("entrez une chaine de caractere: ")
motif="thon"
ch_new=ch.lower()
motif_lower=motif.lower()
n=len(ch_new)
m=len(motif_lower)
trouve = False
index_trouve = -1
for i in range(n-m+1):
    correspondance = True
    for j in range(m):
        if ch_new[i+j] != motif_lower[j]:
            correspondance = False
            break
    if correspondance:
        trouve = True
        index_trouve = i
        break
if trouve:
    print(f"Le motif '{motif}' a été trouvé dans la chaîne '{ch}' à l'index {index_trouve}.")
else:
    print(f"Le motif '{motif}' n'a pas été trouvé dans la chaîne '{ch}'.")