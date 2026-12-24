from data import *

def existe(s):
    global packages
    for L in packages:
        if L["package_id"] == s:
            return True
    return False

def add_package(LV):
    global packages
    ts = existe(LV["package_id"])
    if ts == True:
        print("Impossible d'ajouter un package deja existe")
    elif LV["available_places"] > 0:
        packages.append(LV)
        print("Package ajoute")
    else:
        print("Le nombre de places disponibles est invalide. Impossible d'ajouter ce package")

def delete_package(s):
    global packages
    ts = existe(s)
    if ts == True:
        for i in range(len(packages)):
            if packages[i]["package_id"] == s:
                packages.pop(i)
                print("Package supprime")
                break
    else:
        print("Package n'existe pas dans la liste")

def update_places(package_id, quantity):
    global packages
    ts = existe(package_id)
    if ts == True:
        for i in range(len(packages)):
            if packages[i]["package_id"] == package_id:
                nb = packages[i]["available_places"] + quantity
                if nb >= 0:
                    packages[i]["available_places"] = nb
                    print("Le nombre de places disponibles est modifie")
                else:
                    print("La quantite demandee est invalide")
    else:
        print("Package n'existe pas dans la liste")