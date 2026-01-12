import json
import os
import products  # import products module for stock

fichier_json = "commandes.json"
commandes_list = []
commandes_keys = ["id", "idProduit", "Quantite", "Montant"]

###### JSON HANDLING ######

def charger_commandes():
    global commandes_list
    if os.path.exists(fichier_json):
        with open(fichier_json, "r", encoding="utf-8") as file:
            commandes_list = json.load(file)
    else:
        commandes_list = []

def sauvegarder_commandes():
    with open(fichier_json, "w", encoding="utf-8") as file:
        json.dump(commandes_list, file, indent=4, ensure_ascii=False)

###### CRUD COMMANDES ######

def ajt_commandes():
    products.charger_produits()
    commande = {}

    # Show products
    print("Produits Disponibles:")
    id_prdct_dispo = []
    for produit in products.produits_list:
        print(f"ID: {produit['id']}, {produit['description']}, Quantite: {produit['Quantite']}, Prix: {produit['Prix']}")
        id_prdct_dispo.append(produit['id'])

    # Choose product
    product_id = int(input("Choisir ID du produit: "))
    while product_id not in id_prdct_dispo:
        print("Ce produit n'est pas disponible")
        product_id = int(input("Choisir un autre ID du produit: "))

    # Choose quantity
    quantite = int(input("Donnez Quantite de commande: "))
    for produit in products.produits_list:
        if produit["id"] == product_id:
            if quantite > produit["Quantite"]:
                print("Stock insuffisant")
                return
            produit["Quantite"] -= quantite
            prix_unitaire = produit["Prix"]
            products.sauvegarder_produits()
            break

    # Auto-increment ID
    if commandes_list:
        commande_id = max(c["id"] for c in commandes_list) + 1
    else:
        commande_id = 1

    # Fill commande dict
    commande["id"] = commande_id
    commande["idProduit"] = product_id
    commande["Quantite"] = quantite
    commande["Montant"] = quantite * prix_unitaire

    commandes_list.append(commande)
    sauvegarder_commandes()
    print("Commande ajoutée:", commande)

def modif_commandes():
    charger_commandes()
    if not commandes_list:
        print("Aucune commande disponible")
        return

    print("Commandes Disponibles:")
    for c in commandes_list:
        print(f"ID: {c['id']}, Produit ID: {c['idProduit']}, Quantite: {c['Quantite']}, Montant: {c['Montant']}")

    id_modif = int(input("Choisir ID de la commande à modifier: "))
    if id_modif not in [c["id"] for c in commandes_list]:
        print("Commande non disponible")
        return

    for commande in commandes_list:
        if commande["id"] == id_modif:
            new_quantite = int(input("Nouvelle Quantité: "))
            # Restore stock and check
            products.charger_produits()
            produit = next((p for p in products.produits_list if p["id"] == commande["idProduit"]), None)
            if produit:
                produit["Quantite"] += commande["Quantite"]
                if new_quantite > produit["Quantite"]:
                    print("Stock insuffisant")
                    produit["Quantite"] -= commande["Quantite"]
                    return
                commande["Quantite"] = new_quantite
                commande["Montant"] = new_quantite * produit["Prix"]
                produit["Quantite"] -= new_quantite
                products.sauvegarder_produits()
            sauvegarder_commandes()
            print("Commande modifiée:", commande)
            break

def supprimer_commandes():
    charger_commandes()
    if not commandes_list:
        print("Aucune commande disponible")
        return

    print("Commandes Disponibles:")
    for c in commandes_list:
        print(f"ID: {c['id']}, Produit ID: {c['idProduit']}, Quantite: {c['Quantite']}, Montant: {c['Montant']}")

    id_sup = int(input("Choisir ID de la commande à supprimer: "))
    for index, commande in enumerate(commandes_list):
        if commande["id"] == id_sup:
            # Restore stock
            products.charger_produits()
            produit = next((p for p in products.produits_list if p["id"] == commande["idProduit"]), None)
            if produit:
                produit["Quantite"] += commande["Quantite"]
                products.sauvegarder_produits()
            # Delete commande
            del commandes_list[index]
            sauvegarder_commandes()
            print("Commande supprimée")
            break

###### MAIN ######
if __name__ == "__main__":
    charger_commandes()
    # Uncomment to test
    # ajt_commandes()
    # modif_commandes()
    # supprimer_commandes()
