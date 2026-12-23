ch= input("entrez une chaine de caractere: ")
RT=""
i=0
while i<len(ch):
    nb=1
    while i + 1 < len(ch) and ch[i] == ch[i+1]:
        nb+= 1
        i+=1
    RT+= ch[i]+str(nb)
    i+=1 
print(RT.upper())