A=int(input("Entrez un entier : "))
B=int(input("Entrez un autre entier : "))
C=int(input("Entrez un troisième entier : "))
D=int(input("Entrez un quatrième entier : "))
if A > B and A > C and A > D:
    print("Le plus grand entier est :", A)
elif B > A and B > C and B > D:
    print("Le plus grand entier est :", B)
elif C > A and C > B and C > D:
    print("Le plus grand entier est :", C)
else:
    print("Le plus grand entier est :", D)