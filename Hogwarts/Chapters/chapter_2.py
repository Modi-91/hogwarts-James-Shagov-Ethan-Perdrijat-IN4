from utils.input_utils import *
from universe.character import attributes
def meet_friends():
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
        attributes[attrib]+=1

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
    print("Your updated attributes:", attributes)
    return NewFriends
meet_friends()

