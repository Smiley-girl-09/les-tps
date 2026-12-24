import management  # pyright: ignore[reportMissingModuleSource]
from display import display_max_price, display_packages, display_top_destination  # pyright: ignore[reportMissingModuleSource]

def display_menu():
    print("=============== SEJOUR MANAGEMENT MENU ===============")
    print("\t1. Ajouter un séjour")
    print("\t2. Supprimer un séjour")
    print("\t3. Rechercher un séjour")
    print("\t4. Afficher le séjour le plus cher")
    print("\t5. Afficher toutes les offres")
    print("\t6. Modifier les places disponibles")
    print("\t7. Afficher la destination la plus proposée")
    print("\t0. Exit")
    print("======================================================")

while True:
    display_menu()
    ch = input("Enter your choice: ")
    match ch:
        case "1":
            package_id = input("Enter Package ID: ")
            destination = input("Enter Destination: ")
            duration = float(input("Enter Duration: "))
            price = float(input("Enter Price: "))
            available_places = int(input("Enter Available Places: "))
            season = input("Enter Season: ")
            LV = {
                "package_id": package_id,
                "destination": destination,
                "duration": duration,
                "price": price,
                "available_places": available_places,
                "season": season,
            }
            management.add_package(LV)
        case "2":
            package_id = input("Enter Package ID of the package to delete: ")
            management.delete_package(package_id)
        case "3":
            package_id = input("Enter Package ID of the package to search: ")
            management.search_package(package_id)
        case "4":
            management.display_max_price()
        case "5":
            management.display_packages()
        case "6":
            package_id = input("Enter Package ID of the package to update: ")
            quantity = int(input("Enter the quantity to add (negative to remove): "))
            management.update_places(package_id, quantity)
        case "7":
            display_top_destination()
        case "0":
            break
            