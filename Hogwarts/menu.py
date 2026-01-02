from Hogwarts.Chapters.chapter_1 import *
from Hogwarts.Chapters.chapter_2 import *
from Hogwarts.Chapters.chapter_3 import *
from Hogwarts.Chapters.chapter_4 import *


def display_main_menu():
    print("1. Start Chapter 1 – Arrival in the magical world. "
          "2. Exit the game.")
    return


def launch_menu_choice():
    houses = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0
    }

    en_cours = True
    while en_cours:
        display_main_menu()
        choice = input()
        if choice == "1":
            start_chapter_1()
            start_chapter_2()
            start_chapter_3()
            start_chapter_4()
        elif choice == "2":
            print("Thank you for playing.")
            en_cours = False
        else:
            print("Error : invalid choice. please chose '1' to play or '2' to quit the game.")