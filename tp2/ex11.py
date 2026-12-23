entier=int(input("saisissez un entier:"))
if 1<= entier <=7:
    if entier ==1:
        print("LUNDI")
    elif entier ==2:
        print("MARDI")
    elif entier ==3:
        print("MERCREDI")
    elif entier ==4:
        print("JEUDI")
    elif entier ==5:
        print("VENDREDI")
    elif entier ==6:
        print("SAMEDI")
    elif entier ==7:
        print("DIMANCHE")
else:
    print("ERREUR, l'entier doit etre compris entre 1 et 7")