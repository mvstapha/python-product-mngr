import json 
import os
fichier_json = "clients.json"
clients_list = []
client_keys = ["id","nom","prenom","address"]

###### JSON HANDLING ######

def charger_clients():
    global clients_list
    if os.path.exists(fichier_json):
        with open(fichier_json, "r", encoding="utf-8") as file: #with ... as : is better and safer, no need to close the file every time , it does it auto file.close()
            clients_list = json.load(file)
    else:
        clients_list = []

def sauvegarder_clients():
    with open(fichier_json,"w",encoding="utf-8") as file:
        json.dump(clients_list, file, indent=4, ensure_ascii=False) #indent4 is for formatting and each line gets 4 spaces --- ensure_ascii to keep special words from converting to eg: /33abx

###### JSON HANDLING ######

def ajt_clients():
    client = {}
    for key in client_keys:
        valeur_key = input(f"Donnez {key} du client: ")
        if key == "id":
            valeur_key = int(valeur_key)
        client[key]=valeur_key
    clients_list.append(client)
    sauvegarder_clients()

def modif_clients():
    id_disponible = []
    print("Clients Disponibles: ")
    for client in clients_list:
        print(f"ID: {client["id"]}")
        id_disponible.append(client["id"])
    choisire_client_modifier = int(input("Choisire ID du client a modifier: "))
    if choisire_client_modifier not in id_disponible:
        print("Ce Client n'est pas disponible")
    else:
        for client in clients_list:
            if client["id"] == choisire_client_modifier:
                for new_key in client_keys:
                    new_key_valeur = input(f"Donnez le nouveau {new_key}: ")
                    if new_key == "id":
                        new_key_valeur = int(new_key_valeur)
                    client[new_key]=new_key_valeur
                sauvegarder_clients()

def supprimer_clients():
    id_disponible = []
    print("Clients Disponibles: ")
    for client in clients_list:
        print(f"ID: {client['id']}")
        id_disponible.append(client["id"])
    choisire_client_supprimer = int(input("Choisire ID du produit a supprimer: "))
    if choisire_client_supprimer not in id_disponible:
        print("Ce Client n'est pas disponible")
    else:
        for index, client in enumerate(clients_list):
            if client["id"] == choisire_client_supprimer:
                sure = input("Vous etes sur de supprimer? Oui/Non : ")
                sure = sure.lower()
                if sure == "oui":
                    del clients_list[index]
                    sauvegarder_clients()
                    break
                else:
                    print("Votre Client n'est pas supprimer")

