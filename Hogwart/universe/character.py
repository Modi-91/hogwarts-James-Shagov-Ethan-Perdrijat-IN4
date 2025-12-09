from Hogwart.utils.input_utils import *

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
Inventory=[]
Spells=[]

attributes={
    "courage": 0,
    "ambition":0,
    "loyalty":0,
    "intelligence":0
    }

def at(attributes):
    print("choose your attributes")
    for elt in attributes:
        print(elt, end=' ')
        x = ask_number('level (1-10): ',min_val=1,max_val=10)
        attributes[elt]=x
    return attributes

def init_character(last_name, first_name, attributes):
    dico = {}
    last_name = ask_text("Enter the last name of your character")
    dico["Last Name"] = last_name
    first_name = ask_text("Enter the first name of your character")
    dico["First Name"] = first_name
    dico["Money"]=100
    dico["Inventory"]=Inventory
    dico["Spells"]=Spells
    dico["Attributes"]=at(attributes)
    return dico
print(init_character())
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
    print('character profile :')
    print('last name :', character["Last Name"])
    print('first_name :', character["First Name"])
    print('money :',character["Money"])
    print('inventory :',character["Inventory"])
    print('spells :',character["Spells"])
    print('attributes :',character["Attributes"])

########################################################################################################################
#Fonction n°3
#This function receives a positive or negative integer (the amount parameter) and adds it to the
#player's character's current amount of money.

def modify_money(character, amount):
    character["Money"]+=amount


########################################################################################################################
#Fonction n°4
#This function adds an item to the list corresponding to the field specified by the key parameter in
#the character dictionary. The key can be either 'Inventory' or 'Spells'. The item, passed as a string,
#is appended to the specified list.

def add_item(character, key, item):
    character[key]+=item