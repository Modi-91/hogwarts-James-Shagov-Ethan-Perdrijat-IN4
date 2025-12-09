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
    print(init_character(last_name, first_name, attributes))
