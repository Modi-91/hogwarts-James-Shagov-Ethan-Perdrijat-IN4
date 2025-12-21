character={}

from universe.character import *
from universe.house import *
from utils.input_utils import *
import random
def learn_spells(character,file_path="../data/spells.json"):
    allthespells=read_json_file("../data/spells.json")
    print("You begin your magic lessons at Hogwarts...")

    if "spells" not in character:
        character["spells"] = []

    neededspells={
        "Offensive": 1,
        "Defensive": 1,
        "Utility": 3
    }

    typeofspells={
        "Offensive": [],
        "Defensive": [],
        "Utility": []
    }

    for spell in allthespells:
        spelltype = spell["type"]
        if spelltype in typeofspells:
            typeofspells[spelltype].append(spell)

    spells=[]

    for spelltype,nb in neededspells.items():
        availablespells=typeofspells[spelltype]
        for i in range(nb):
            if availablespells:
                spell=random.choice(availablespells)
                availablespells.remove(spell)
                spells.append(spell)
                character["spells"].append(spell)

                print("You have just learned a new spell:", spell["name"],"(",spell["type"],')')
                input("Press Enter to continue...")
                print()

    print("You have completed your basic spell training at Hogwarts!")
    print()
    print("Here are the spells you now master:")
    print()
    for spell in spells:
        print(spell["name"],"(",spell["type"],'):',spell["description"])


    return character
learn_spells(character,'file_path="../data/spells.json")')

