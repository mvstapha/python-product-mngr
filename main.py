import products
import clients
import commandes

# Load all data at start
products.charger_produits()
clients.charger_clients()
commandes.charger_commandes()

###### SUBMENUS ######

def menu_produits():
    while True:
        print("\n--- GÉRER PRODUITS ---")
        print("1. Ajouter produit")
        print("2. Modifier produit")
        print("3. Supprimer produit")
        print("4. Retour au menu principal")
        choix = input("Votre choix: ")

        if choix == "1":
            products.ajt_produits()
        elif choix == "2":
            products.modif_produits()
        elif choix == "3":
            products.supprimer_produits()
        elif choix == "4":
            break
        else:
            print("Choix invalide")

def menu_clients():
    while True:
        print("\n--- GÉRER CLIENTS ---")
        print("1. Ajouter client")
        print("2. Modifier client")
        print("3. Supprimer client")
        print("4. Retour au menu principal")
        choix = input("Votre choix: ")

        if choix == "1":
            clients.ajt_clients()
        elif choix == "2":
            clients.modif_clients()
        elif choix == "3":
            clients.supprimer_clients()
        elif choix == "4":
            break
        else:
            print("Choix invalide")

def menu_commandes():
    while True:
        print("\n--- GÉRER COMMANDES ---")
        print("1. Ajouter commande")
        print("2. Modifier commande")
        print("3. Supprimer commande")
        print("4. Retour au menu principal")
        choix = input("Votre choix: ")

        if choix == "1":
            commandes.ajt_commandes()
        elif choix == "2":
            commandes.modif_commandes()
        elif choix == "3":
            commandes.supprimer_commandes()
        elif choix == "4":
            break
        else:
            print("Choix invalide")

###### MAIN MENU ######

def main():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Gérer Produits")
        print("2. Gérer Clients")
        print("3. Gérer Commandes")
        print("4. Quitter")
        choice = input("Votre choix: ")

        if choice == "1":
            menu_produits()
        elif choice == "2":
            menu_clients()
        elif choice == "3":
            menu_commandes()
        elif choice == "4":
            print("Au revoir!")
            break
        else:
            print("Choix invalide")

if __name__ == "__main__":
    main()