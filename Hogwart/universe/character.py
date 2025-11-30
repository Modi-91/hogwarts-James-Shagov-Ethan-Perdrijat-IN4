########################################################################################################################
#Fonction n°1
#Cette fonction crée un dictionnaire pour représenter le personnage du joueur, en utilisant la structure suivante:
#    {
#    "Last Name": valeur_chaîne_du_nom, [cite: 236, 238]
#    "First Name": valeur_chaîne_du_prénom, [cite: 237, 239]
#    "Money": valeur_entière_de_l'argent, [cite: 240]
#    "Inventory": liste_vide, [cite: 241]
#    "Spells": liste_vide, [cite: 242]
#    "Attributes": dictionnaire_d'attributs [cite: 243]
#    }

def init_character(last_name, first_name, attributes):
    attributes = {last_name:"", first_name:""}
    last_name = input("Enter the last name of your character: ")
    first_name = input("Enter the first name of your character: ")
    attributes[last_name] = last_name
    attributes[first_name] = first_name
    return attributes



########################################################################################################################
#Fonction n°2
#Cette fonction affiche les informations du personnage:
#
#Nom complet
#
#Montant d'argent disponible
#
#Attributs
#
#Contenu de l'inventaire
#
#Sorts maîtrisés
#
#Toute nouvelle information qui pourrait être ajoutée au personnage plus tard.

def display_character(character):
    return

########################################################################################################################
#Fonction n°3
#
#
#
#
#
#

def add_item(character, key, item):
    return
