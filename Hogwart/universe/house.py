########################################################################################################################
#Fonction n°1
#This function is used to update the score of a specific house. It takes as a parameter a dictionary
#where the keys are the house names and the values are their current points :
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
            Winners.append(houses[house])





########################################################################################################################
#Fonction n°3

def assign_house(character, questions):
    return