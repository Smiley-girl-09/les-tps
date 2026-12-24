from management import existe, packages

def search_package(package_id):
    global packages
    p = existe(package_id)
    if p == True:
        for i in range(len(packages)):
            if packages[i]["package_id"] == package_id:
                print("Package ID:", packages[i]["package_id"])
                print("Destination:", packages[i]["destination"])
                print("Duration:", packages[i]["duration"])
                print("Price:", packages[i]["price"])
                print("Available places:", packages[i]["available_places"])
                print("Season:", packages[i]["season"])
    else:
        print("Package n'existe pas dans la liste")

def display_max_price():
    global packages
    if len(packages) == 0:
        print("La liste est vide")
    else:
        sx = packages[0]["package_id"]
        cx = packages[0]["price"]
        for i in range(1, len(packages)):
            if packages[i]["price"] >= cx:
                sx = packages[i]["package_id"]
                cx = packages[i]["price"]
        search_package(sx)

def display_packages():
    global packages
    if len(packages) == 0:
        print("La liste est vide")
    else:
        for i in range(len(packages)):
            search_package(packages[i]["package_id"])
            print("-" * 30)

def display_top_destination():
    global packages
    if len(packages) == 0:
        print("La liste est vide")
        return
    D = {}
    for i in range(len(packages)):
        c = 0
        for j in range(len(packages)):
            if packages[i]["destination"] == packages[j]["destination"]:
                c = c + 1
        D[packages[i]["destination"]] = c
    if len(D) > 0:
        ax = max(D.values())
        for k in D:
            if D[k] == ax:
                print(k)