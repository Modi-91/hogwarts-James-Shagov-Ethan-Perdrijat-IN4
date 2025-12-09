########################################################################################################################
#Fonction n°1
#Cette fonction doit être appelée chaque fois que l'utilisateur est invité à entrer du texte. Elle garantit que
#l'entrée n'est pas vide ou composée uniquement d'espaces blancs. Si l'utilisateur fournit une entrée invalide,
#la fonction demandera l'entrée de manière répétée jusqu'à ce qu'un texte valide soit saisi, puis retournera l'entrée
#de l'utilisateur

def ask_text(message):
    text=input(message)
    while len(text)<=0 or text.isspace():
        text=input(message)
    text = text.strip()
    return text

########################################################################################################################
#Fonction n°2
#Cette fonction demande à l'utilisateur d'entrer un nombre entier. Les limites min_val et max_val sont facultatives :
#si elles sont spécifiées, la fonction garantit que le nombre saisi se situe dans la plage définie. Si l'utilisateur
#entre une valeur invalide ou en dehors des limites, la fonction redemande la saisie jusqu'à ce qu'un nombre correct
#soit obtenu. Elle retourne ensuite l'entier validé.


def ask_number(message, min_val=None, max_val=None):
    while True:
        try:
            x = int(input(message))
            if min_val is not None and x < min_val:
                print("Error : The value cannot be lower than {}.".format(min_val))
            if max_val is not None and x > max_val:
                print("Error : The value cannot be higher than {}.".format(max_val))
            return x
        except ValueError:
            print("Error : Please enter a valid integer.")


# Exemple d'utilisation :
# niveau = ask_number("Entrez votre niveau (1-10) : ", min_val=1, max_val=10)
# print(f"Niveau choisi : {niveau}")
########################################################################################################################
#Fonction n°3
#Cette fonction affiche une liste numérotée d'options et invite l'utilisateur à faire une sélection en entrant le numéro
#correspondant. Si l'entrée est invalide, c'est-à-dire non numérique ou en dehors de la plage proposée, la fonction
#redemande la saisie jusqu'à ce qu'un choix valide soit effectué. Elle retourne ensuite la valeur choisie parmi les options.

def ask_choice(message, options):
    print(message)
    for i in range(len(options)):
        print(i + 1,'.', options[i])
    choice=int(input("Your choice: "))
    while choice != int:
        while 1>choice or choice>len(options):
            choice=int(input("Your choice: "))
    return choice

########################################################################################################################
#Fonction n°4
#This function takes a file path as a parameter, opens the file in read mode (using UTF-8 encoding
#to correctly handle special characters), reads its contents as JSON using json.load(), and returns
#the data as a Python dictionary or list, depending on the JSON file’s structure.
import json

def read_json_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        print(f"Erreur : Le fichier spécifié n'a pas été trouvé à l'emplacement : {file_path}")
        return None
    except json.JSONDecodeError:
        print(f"Erreur : Le fichier {file_path} n'est pas un fichier JSON valide.")
        return None
