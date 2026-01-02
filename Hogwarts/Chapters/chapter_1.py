from Hogwarts.utils.input_utils import *
from Hogwarts.universe.character import *


def introduction():
    print("""
    *** Welcome, Young Sorcerer! ***

    Welcome to the world of magic, adventure, and ancient mysteries. 
    The sun is rising on a new era, and the very air vibrates with the energy 
    of spells and unexplored quests.

    Your journey begins here, at the threshold of a story that will be written 
    by your choices, your courage, and your talent. 
    The whispers of old legends are growing louder, and forgotten secrets are awakening.

    The time for preparation is over.
    Stand ready. Adventure awaits.

    *** The story begins now! ***
    """)

def create_character():
    last_name = ask_text("Enter the last name of your character")
    first_name = ask_text("Enter the first name of your character")
    print("")
    character = init_character(last_name, first_name, attributes)
    print("")
    print(display_character(character))
    return character

def receive_letter():
    print("An owl flies through the window, delivering a letter sealed with the Hogwarts crest...")
    print("""
    Dear Student,
         
    We are pleased to inform you that you have been accepted to Hogwarts
    School of Witchcraft and Wizardry!
    
    Do you accept this invitation and go to Hogwarts?
    
    1. Yes, of course!
    2. No, I'd rather stay with Uncle Vernon...  
    """)
    x=int(input("Your choice: "))
    if x==2:
        print("""You tear up the letter, and Uncle Vernon cheers:
        
            “EXCELLENT! Finally, someone NORMAL in this house!”
            
            The magical world will never know you existed... Game over.
            """)
    return

def meet_hagrid():
    print("""
    Hagrid: 'Hello Harry! I’m here to help you with your shopping on Diagon Alley.'
    
    Do you want to follow Hagrid?

    1. Yes
    2. No
    """)
    x=int(input("Your choice: "))
    if x == 1:
        print("Hagrid gently insists and takes you along anyway!")
    return

CATALOGUE_ITEMS = {
    1: {"name": "Magic Wand", "price": 35, "required": True},
    2: {"name": "Wizard Robe", "price": 20, "required": True},
    3: {"name": "Tin Cauldron", "price": 15, "required": False},
    4: {"name": "Potions Book", "price": 25, "required": True},
    5: {"name": "Magic Quill", "price": 5, "required": False},
    6: {"name": "Enchanted Book", "price": 30, "required": False},
    7: {"name": "Copper Scale", "price": 10, "required": False},
    8: {"name": "Invisibility Cloak", "price": 100, "required": False},
}

CATALOGUE_PETS = {
    1: {"name": "Owl", "price": 20},
    2: {"name": "Cat", "price": 15},
    3: {"name": "Rat", "price": 10},
    4: {"name": "Toad", "price": 5},
}

REQUIRED_ITEMS = ["Magic Wand", "Wizard Robe", "Potions Book"]


# --- Fonction Principale ---

def buy_supplies(character):
    """
    Permet au personnage d'acheter les fournitures scolaires requises sur Diagon Alley.
    Le joueur doit acheter les trois articles essentiels et choisir un animal de compagnie.
    Si le budget est insuffisant ou si un article obligatoire est oublié, le joueur perd.
    """

    print("Welcome to Diagon Alley!")
    current_money = character['Money']
    required_to_buy = REQUIRED_ITEMS.copy()

    # --- Étape 1: Afficher le catalogue ---
    print("\nCatalog of available items:")
    for num, item in CATALOGUE_ITEMS.items():
        req_status = " (required)" if item['required'] else ""
        print(f"{num}. {item['name']} - {item['price']} Galleons{req_status}")

    # --- Étape 2: Achat des articles requis ---
    while required_to_buy:
        print("\n" + "=" * 30)
        print(f"You have {current_money} Galleons.")
        print(f"Remaining required items: {', '.join(required_to_buy)}")

        # Saisie utilisateur sécurisée
        try:
            choice = input("Enter the number of the item to buy: ")
            if choice.lower() == 'exit':
                print("Game ended by user.")
                return False  # Terminer le jeu

            item_number = int(choice)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        # Validation de l'article choisi
        if item_number not in CATALOGUE_ITEMS:
            print("Invalid item number.")
            continue

        chosen_item = CATALOGUE_ITEMS[item_number]
        item_name = chosen_item['name']
        item_price = chosen_item['price']

        # Vérification du budget
        if current_money < item_price:
            print(f"You do not have enough Galleons to buy the {item_name} (need {item_price}).")

            # Si l'article manquant est un article obligatoire, le joueur perd
            if item_name in required_to_buy:
                print("\n!!! Game Over !!!")
                print("You could not afford a mandatory item.")
                return False  # Le joueur perd
            continue

        # Processus d'achat
        current_money -= item_price
        character['Inventory'].append(item_name)

        print(f"You bought: {item_name} (-{item_price} Galleons).")

        # Mettre à jour la liste des articles obligatoires restants
        if item_name in required_to_buy:
            required_to_buy.remove(item_name)

        # Si un article obligatoire n'est pas acheté *avant* la fin des boucles...
        # Le `while required_to_buy:` gère déjà cela. On vérifie juste si les
        # achats obligatoires ont été complétés pour avancer.

    print("\nAll required items have been purchased!")
    print("It's time to choose your Hogwarts pet!")

    # --- Étape 3: Choix de l'animal de compagnie ---

    print(f"\nYou have {current_money} Galleons.")
    print("\nAvailable pets:")
    for num, pet in CATALOGUE_PETS.items():
        print(f"{num}. {pet['name']} - {pet['price']} Galleons")

    pet_chosen = False
    while not pet_chosen:
        print("\nWhich pet do you want?")
        print("1. Owl\n2. Cat\n3. Rat\n4. Toad")

        try:
            pet_choice = input("Your choice: ")
            if pet_choice.lower() == 'exit':
                print("Game ended by user.")
                return False

            pet_number = int(pet_choice)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if pet_number not in CATALOGUE_PETS:
            print("Invalid pet number.")
            continue

        chosen_pet = CATALOGUE_PETS[pet_number]
        pet_name = chosen_pet['name']
        pet_price = chosen_pet['price']

        # Vérification du budget pour l'animal de compagnie
        if current_money < pet_price:
            # Selon la consigne, si l'on ne peut pas acheter l'animal,
            # on ne perd pas le jeu, on doit juste faire un autre choix.
            print(f"You do not have enough Galleons to buy a {pet_name} (need {pet_price}). Please choose another pet.")
            continue

        # Processus d'achat de l'animal
        current_money -= pet_price
        character['Inventory'].append(pet_name)
        print(f"You chose: {pet_name} (-{pet_price} Galleons).")
        pet_chosen = True

    # --- Étape 4: Finalisation et affichage de l'inventaire ---

    character['Money'] = current_money  # Mettre à jour l'argent final

    print("\nAll required items have been successfully purchased! Here is your final inventory:")
    print("\nCharacter Profile:")
    print(f"Last Name : {character['Last Name']}")
    print(f"First Name : {character['First Name']}")
    print(f"Money : {character['Money']}")
    print(f"Inventory : {', '.join(character['Inventory'])}")

    # Affichage des attributs (supposant qu'ils sont présents dans le dictionnaire)
    if 'Attributes' in character:
        print("Attributes :")
        for attr, value in character['Attributes'].items():
            print(f"- {attr} : {value}")

    return

def start_chapter_1():
    print(introduction())
    mon_personnage = create_character()
    print(receive_letter())
    print(meet_hagrid())
    print(buy_supplies(mon_personnage))

    print("End of Chapter 1! Your adventure begins at Hogwarts...")
    print(display_character(mon_personnage))
    return mon_personnage

