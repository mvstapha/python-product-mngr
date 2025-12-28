produits_list = []
produits_keys = ["id","description","Quantite","Prix"]

def ajt_produits():
    produit = {}
    for key in produits_keys:
        valeur_key = input(f"Donnez {key} du produit: ")
        if key in ["id","Quantite","Prix"]:
            valeur_key = int(valeur_key)
        produit[key]=valeur_key
    produits_list.append(produit)

def modif_produits():
    id_disponible = []
    print("Produits Disponibles: ")
    for produit in produits_list:
        print(f"ID: {produit["id"]}")
        id_disponible.append(produit["id"])
    choisire_produit_modifier = int(input("Choisire ID du produit a modifier: "))
    if choisire_produit_modifier not in id_disponible:
        print("Ce Produits n'est pas disponible")
    else:
        for produit in produits_list:
            if produit["id"] == choisire_produit_modifier:
                for new_key in produits_keys:
                    new_key_valeur = input(f"Donnez le nouveau {new_key}: ")
                    if new_key in ["id","Quantite","Prix"]:
                        new_key_valeur = int(new_key_valeur)
                    produit[new_key]=new_key_valeur
                    

def supprimer_produits():
    id_disponible = []
    print("Produits Disponibles: ")
    for produit in produits_list:
        print(f"ID: {produit['id']}")
        id_disponible.append(produit["id"])
    choisire_produit_supprimer = int(input("Choisire ID du produit a supprimer: "))
    if choisire_produit_supprimer not in id_disponible:
        print("Ce Produits n'est pas disponible")
    else:
        for index, produit in enumerate(produits_list):
            if produit["id"] == choisire_produit_supprimer:
                del produits_list[index]
                break

ajt_produits()
print(produits_list)
modif_produits()
print(produits_list)
supprimer_produits()
print(produits_list)