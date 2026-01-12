import json
import os 
fichier_json = "produits.json"
produits_list = []
produits_keys = ["id","description","Quantite","Prix"]

###### JSON HANDLING ######

def charger_produits():
    global produits_list
    if os.path.exists(fichier_json):
        with open(fichier_json, "r", encoding="utf-8") as file: #with ... as : is better and safer, no need to close the file every time , it does it auto file.close()
            produits_list = json.load(file)
    else:
        produits_list = []

def sauvegarder_produits():
    with open(fichier_json,"w",encoding="utf-8") as file:
        json.dump(produits_list,file, indent=4, ensure_ascii=False) #indent4 is for formatting and each line gets 4 spaces --- ensure_ascii to keep special words from converting to eg: /33abx

###### JSON HANDLING ######


def ajt_produits():
    produit = {}
    for key in produits_keys:
        valeur_key = input(f"Donnez {key} du produit: ")
        if key in ["id","Quantite","Prix"]:
            valeur_key = int(valeur_key)
        produit[key]=valeur_key
    produits_list.append(produit)
    sauvegarder_produits()
 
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
                sauvegarder_produits()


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
                sure = input("Vous etes sur de supprimer? Oui/Non : ")
                sure = sure.lower()
                if sure == "oui":
                    del produits_list[index]
                    sauvegarder_produits()
                    break
                else:
                    print("Votre Produit n'est pas supprimer")


