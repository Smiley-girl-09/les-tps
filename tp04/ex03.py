ch=input("Entrez une chaine de caractere:")
RT = ""
j = 1
for i in range(0,len(ch)):
    nb=1
    for d in ch[i+1:]:
        if ch[i]!=d:
            break
        nb+=1
    j+=nb
    RT+=ch[i]+str(nb)
print(RT.upper())