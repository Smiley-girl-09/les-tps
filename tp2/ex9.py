ch=input("entrez un caractere:")
if len(ch)==1:
    if 'A'<= ch <='Z':
        print("c'est un lettre majuscule.")
    elif 'a'<= ch <='z':
        print("c'est une lettre miniscule.")
    else:
        print("autre caractere")
print("veuillez saisir un seul caractere.")