from Hogwarts.universe.character import *
from Hogwarts.universe.house import *


def meet_friends(mon_personnage):
    NewFriends= {"Ron Weasley": ("Hi! I'm Ron Weasley. Mind if I sit with you?",
                                ["Sure, have a seat!", "Sorry, I prefer to travel alone."],
                                {"loyalty": 1, "ambition": 1}),
                 "Hermione": ("Hello, I'm Hermione Granger. Have you ever read 'A History of Magic'?",
                              ["Yes, I love learning new things!", "Uh… no, I prefer adventures over books."],
                                {"intelligence":1,"courage":1}),
                 "Draco": ("I'm Draco Malfoy. It's best to choose your friends carefully from the start, don't you think?",
                            ["Shake his hand politely.", "Ignore him completely.", "Respond with arrogance."],
                           {"ambition":1,"loyalty":1,"courage":1}) }
    for friend,(greeting,options,attribs) in NewFriends.items():
        if friend == "Ron Weasley":
            print("A red-haired boy enters your compartment, looking friendly.")
        elif friend == "Hermione":
            print("A girl enters next, already carrying a stack of books.")
        elif friend == "Draco":
            print("Then a blonde boy enters, looking arrogant.")
        print(greeting)
        index=ask_choice("How do you respond?",options)
        c=0
        for nb in attribs:
            c+=1
            if c==index:
                attrib = nb
                mon_personnage["Attributes"][attrib] += 1

        if friend == "Ron Weasley":
            if index == 0:
                print("Ron smiles: — Awesome! You'll see, Hogwarts is amazing!")
                print()
            else:
                print("Ron looks a bit disappointed but nods understandingly.")
                print()
        elif friend == "Hermione":
            if index == 0:
                print("Hermione smiles, impressed: — Oh, that's rare! You must be very clever!")
                print()
            else:
                print("Hermione raises an eyebrow: — Really? Well, I suppose not everyone appreciates the value of a well-stocked library.")
                print()
        elif friend == "Draco":
            if index == 0:
                print("Draco smirks: — Smart choice. You know how to play the game.")
                print()
            elif index == 1:
                print("Draco frowns, annoyed. — You'll regret that!")
                print()
            else:
                print("Draco narrows his eyes: — We'll see about that.")
                print()


    print()
    print("The train continues its journey. Hogwarts Castle appears on the horizon...")
    print("Your choices already say a lot about your personality!")
    print()
    print("Your updated attributes:", mon_personnage["Attributes"])
    input()
    return NewFriends

def welcome_message():
    print("Welcome to Hogwarts Castle!, Press enter to continue to the following message")
    input()

    print("The great wooden doors of Hogwarts creak open before you. Standing in the")
    print("entrance hall, backlit by floating candles, is an elderly wizard with a long")
    print("silver beard and half-moon spectacles that twinkle with barely contained mischief.")
    input()

    print('"Ah, welcome, welcome!" Professor Dumbledore\'s voice echoes warmly through')
    print('the vast space. "Another year begins, and with it, countless possibilities')
    print('unfold like the pages of an unwritten book."')
    input()

    print("He gestures broadly at the castle around you.")
    input()

    print('"Hogwarts has stood for over a thousand years as a sanctuary of learning,')
    print('friendship, and—dare I say—the occasional bit of well-intentioned rule-bending.')
    print('Within these walls, you will discover not only the secrets of magic, but')
    print('perhaps more importantly, the truth of who you are meant to become."')
    input()

    print("His eyes twinkle behind his spectacles.")
    input()

    print('"Remember, it is our choices that show what we truly are, far more than our')
    print('abilities. Choose wisely, choose bravely, and do try to stay out of the')
    print('Forbidden Forest after dark. The creatures there have rather strong opinions')
    print('about uninvited guests."')
    input()

    print("He smiles kindly.")
    input()

    print('"Now then, shall we see where the Sorting Hat believes you belong?"')
    print()
    input("Press Enter to continue to the Sorting Ceremony...")

def sorting_ceremony(mon_personnage):
    print("The sorting ceremony begins in the Great Hall...")
    print("The Sorting Hat observes you for a long time before asking its questions:")
    print()
    assign_house(mon_personnage, questions)
    print("Summary of scores:")
    for house in houses_:
        print(house,":",houses_[house]," points")
    finalhouse=display_winning_house(houses_)
    print("The sorting hat exclaims:", finalhouse, "!!!")
    print("You join the", finalhouse, "students to loud cheers!")
    input("Press Enter to enter your new common room")
    mon_personnage["House"] = finalhouse
    return mon_personnage

def enter_common_room(mon_personnage):
    houses=read_json_file('data/houses.json')
    finalhouse=display_winning_house(houses_)
    print('You follow the prefects through the castle corridors...')
    print()
    for house in houses:
        if house == finalhouse:
            house_info=houses[house]
            print(house_info["emoji"],house_info["description"])
            print()
            print(house_info["installation_message"])
            print()
            colors=",".join(house_info["colors"])
            print("Your house colors: ",colors)

def start_chapter_2(mon_personnage):
    meet_friends(mon_personnage)
    welcome_message()
    sorting_ceremony(mon_personnage)
    enter_common_room(mon_personnage)
    display_character(mon_personnage)
    print(" " * 20 + "✨ CHAPTER 2 COMPLETE ✨")
    print()
    print("As you settle into your dormitory, you can hardly believe")
    print("that you're finally here—a student at Hogwarts School of")
    print("Witchcraft and Wizardry.")
    input()
    print("Tomorrow, your magical education begins...")
    input()
    print(" Get ready for your first day of classes! ")
    print()
