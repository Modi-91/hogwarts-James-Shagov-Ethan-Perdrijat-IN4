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
    cleantext = text.strip()
    return cleantext

########################################################################################################################
#Fonction n°2
#Cette fonction demande à l'utilisateur d'entrer un nombre entier. Les limites min_val et max_val sont facultatives :
#si elles sont spécifiées, la fonction garantit que le nombre saisi se situe dans la plage définie. Si l'utilisateur
#entre une valeur invalide ou en dehors des limites, la fonction redemande la saisie jusqu'à ce qu'un nombre correct
#soit obtenu. Elle retourne ensuite l'entier validé.

def ask_number(message, min_val=None, max_val=None):
    val=int(input(message))
    while val!=int:
        val=int(input(message))
    if min_val is not None and max_val is not None:
        while val<min_val or val>max_val:
            val=int(input(message))
    return val

########################################################################################################################
#Fonction n°3
#Cette fonction affiche une liste numérotée d'options et invite l'utilisateur à faire une sélection en entrant le numéro
#correspondant. Si l'entrée est invalide, c'est-à-dire non numérique ou en dehors de la plage proposée, la fonction
#redemande la saisie jusqu'à ce qu'un choix valide soit effectué. Elle retourne ensuite la valeur choisie parmi les options.

def ask_choice(message, options):
    for i in options:
        print(i,options[i])
    choice=int(input(message))
    while choice != int:
        while 1>choice or choice>len(options):
            choice=int(input(message))
        choice = int(input(message))
    return choice