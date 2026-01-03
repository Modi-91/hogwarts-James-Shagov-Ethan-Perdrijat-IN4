from Hogwarts.Chapters.chapter_1 import *
from Hogwarts.Chapters.chapter_2 import *
from Hogwarts.Chapters.chapter_3 import *
from Hogwarts.Chapters.chapter_4 import *


def display_main_menu():
    print("1. Start Chapter 1 – Arrival in the magical world. "
          "\n""2. Exit the game.")
    return


def launch_menu_choice():
    houses = {
        "Gryffindor": 0,
        "Slytherin": 0,
        "Hufflepuff": 0,
        "Ravenclaw": 0
    }

    en_cours = True
    while en_cours:
        display_main_menu()
        choice = input("Your choice: ")

        if choice == "1":
            print("--- Chapter 1 ---")
            character_ = start_chapter_1()

            print("--- Chapter 2 ---")
            start_chapter_2(character_)

            print("--- Chapter 3 ---")
            start_chapter_3(character_, houses)

            print("--- Chapter 4 ---")
            start_chapter_4_quidditch(character_, houses)
            print("\nCongratulations! The adventure is over. The game will now close.")
            en_cours = False

        elif choice == "2":
            print("Thank's for playing.")
            en_cours = False

        else:
            print("Error : invalid choice. please chose '1' to play or '2' to quit the game.")