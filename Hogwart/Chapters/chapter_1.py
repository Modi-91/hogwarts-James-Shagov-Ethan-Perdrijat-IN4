from Hogwart.universe.character import*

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

def buy_supplies(character):
    inventory_data = load_file("hogwarts/data/inventory.json")
    print("""
    """)



print(introduction())
print(create_character())
print(receive_letter())
print(meet_hagrid())