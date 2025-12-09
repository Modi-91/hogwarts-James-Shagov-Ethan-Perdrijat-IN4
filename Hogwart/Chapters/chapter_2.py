from Hogwart.utils.input_utils import *
from Hogwart.universe.character import attributes
def meet_friends():
    NewFriends= {"Ron Wesley": ("Hi! I'm Ron Weasley. Mind if I sit with you?",
                                ["Sure, have a seat!", "Sorry, I prefer to travel alone."],
                                {"loyalty": 1, "ambition": 1}),
                 "Hermione": ("Hello, I'm Hermione Granger. Have you ever read 'A History of Magic'?",
                              ["Yes, I love learning new things!", "Uh… no, I prefer adventures over books."],
                                {"intelligence":1,"courage":1}),
                 "Draco": ("I'm Draco Malfoy. It's best to choose your friends carefully from the start, don't you think?",
                            ["Shake his hand politely.", "Ignore him completely.", "Respond with arrogance."],
                           {"ambition":1,"loyalty":1,"courage":1}) }
    for friend,(greeting,options,attribs) in NewFriends.items():
        print(greeting)
        index=ask_choice("How do you respond?",options)
        attrib=attribs[index]
        if attrib == "courage":
            attributes["courage"]+=1
        elif attrib == "ambition":
            attributes["ambition"]+=1
        elif attrib == "loyalty":
            attributes["loyalty"]+=1
            print(attributes)
        elif attrib == "intelligence":
            attributes["intelligence"]+=1
    return NewFriends
meet_friends()

