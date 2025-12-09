########################################################################################################################
#Fonction n°1
#This function is used to update the score of a specific house. It takes as a parameter a dictionary
#where the keys are the house names and the values are their current points :
import random
houses = {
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

def update_house_points(houses, house_name, points):
    houses[house_name] += points
    return houses
########################################################################################################################
#Fonction n°2
#This function displays the house with the highest score at a given moment. It receives a dictionary
#of houses with the current scores as a parameter. If only one house is in the lead, it is displayed
#as the winner. In the event of a tie, all the houses that are tied are listed.

def display_winning_house(houses):
    Winners=[]
    max = 0
    for house in houses:
        if houses[house] > max:
            max = houses[house]
    for house in houses:
        if houses[house]==max:
            Winners.append(house)
    finalres = random.choice(Winners)
    print("Your future house will be:",finalres)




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
    "courage": 4,
    "ambition":2,
    "loyalty":1,
    "intelligence":0
    }

def assign_house(houses, attributes, questions):
    print("--- Initialisation des scores ---")
    houses["Gryffindor"] = 2 * attributes.get("courage", 0)
    houses["Slytherin"] = 2 * attributes.get("ambition", 0)
    houses["Hufflepuff"] = 2 * attributes.get("loyalty", 0)
    houses["Ravenclaw"] = 2 * attributes.get("intelligence", 0)
    for i, (question, reponses, maisons_associees) in enumerate(questions):
        print(f"\n Question {i + 1}: {question}")
        for j, reponse in enumerate(reponses):
            print(f"  [{j + 1}] {reponse}")
        while True:
            try:
                choix = input(f"Your choice: ")
                choix_index = int(choix) - 1
                if 0 <= choix_index < len(reponses):
                    maison_gagnee = maisons_associees[choix_index]
                    houses[maison_gagnee] += 3
                    break
                else:
                    print(f" Invalid value. Please choose a value between 1 and {len(reponses)}.")
            except ValueError:
                print(" Invalid value. Please enter a number.")
    print("Summary of scores:")
    for house in houses:
        print(house,":",houses[house]," points")
    display_winning_house(houses)

    return houses

assign_house(houses, attributes, questions)

