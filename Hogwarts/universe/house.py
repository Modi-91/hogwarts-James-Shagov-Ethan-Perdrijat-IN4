from Hogwarts.utils.input_utils import *
import random

########################################################################################################################
#Fonction n°1
#This function is used to update the score of a specific house. It takes as a parameter a dictionary
#where the keys are the house names and the values are their current points :


houses_ = {
 "Gryffindor": 0,
 "Slytherin": 0,
 "Hufflepuff": 0,
 "Ravenclaw": 0
}
#The house_name parameter specifies which house’s score should be adjusted, and points is the
#number of points to add (or subtract if negative). If the house exists, the function updates its score
#and displays a message showing the change and the new total. If the house cannot be found, a
#warning message is displayed. This function does not return a value but modifies the dictionary
#passed as a parameter directly

def update_house_points(houses_, house_name, points):
    houses_[house_name] += points
    return houses_
########################################################################################################################
#Fonction n°2
#This function displays the house with the highest score at a given moment. It receives a dictionary
#of houses with the current scores as a parameter. If only one house is in the lead, it is displayed
#as the winner. In the event of a tie, all the houses that are tied are listed.

def display_winning_house(houses_):
    Winners=[]
    max = 0
    for house in houses_:
        if houses_[house] > max:
            max = houses_[house]
    for house in houses_:
        if houses_[house]==max:
            Winners.append(house)
    finalhouse = random.choice(Winners)
    return finalhouse





########################################################################################################################
#Fonction n°3This function determines a player’s house by combining the character’s personal attributes with
#their answers to the Sorting Hat’s personality test during the sorting ceremony. It takes the
#following parameters:
#This function determines a player’s house by combining the character’s personal attributes with
#their answers to the Sorting Hat’s personality test during the sorting ceremony. It takes the
#following parameters:
questions = [
 ("You see a friend in danger. What do you do?",
 ["Rush to help", "Think of a plan", "Seek help", "Stay calm and observe"],
 ["Gryffindor", "Slytherin", "Hufflepuff", "Ravenclaw"]),
 ("Which trait describes you best?",
 ["Brave and loyal", "Cunning and ambitious", "Patient and hardworking", "Intelligent and curious"],
 ["Gryffindor", "Slytherin", "Hufflepuff", "Ravenclaw"]),
 ("When faced with a difficult challenge, you...",
 ["Charge in without hesitation", "Look for the best strategy", "Rely on your friends","Analyze the problem"],
 ["Gryffindor", "Slytherin", "Hufflepuff", "Ravenclaw"])
 ]
attributes={
    "courage": 0,
    "ambition":0,
    "loyalty":0,
    "intelligence":0
    }


def assign_house(character, questions):
    # Correction : Utiliser les crochets pour accéder aux 'Attributes' du dictionnaire character
    attrs = character["Attributes"]
    houses_["Gryffindor"] = 2 * attrs.get("courage", 0)
    houses_["Slytherin"] = 2 * attrs.get("ambition", 0)
    houses_["Hufflepuff"] = 2 * attrs.get("loyalty", 0)
    houses_["Ravenclaw"] = 2 * attrs.get("intelligence", 0)

    for step in questions:
        choice = ask_choice(step[0], step[1])
        # On récupère le nom de la maison correspondant au choix (1, 2, 3 ou 4)
        house_list = ["Gryffindor", "Slytherin", "Hufflepuff", "Ravenclaw"]
        house_name = house_list[choice - 1]
        update_house_points(houses_, house_name, 3)

    return houses_




