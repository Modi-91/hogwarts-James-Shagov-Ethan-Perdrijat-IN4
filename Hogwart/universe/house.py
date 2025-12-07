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
    if not houses:
        print("Aucun score de maison à afficher.")
        return
    max_score = max(houses.values())
    winners = []
    for house_name, score in houses.items():
        if score == max_score and max_score > 0:  # S'assurer que le score n'est pas zéro partout
            winners.append(house_name)
    if len(winners) == 0:
        print("Il semble qu'aucun score n'ait été attribué. Le Choixpeau est confus!")
    elif len(winners) == 1:
        print(f"Le Choixpeau a parlé ! Votre maison est : **{winners[0].upper()}** avec {max_score} points !")
    else:
        print(f"Égalité ! Vous avez un score de **{max_score}** points pour les maisons suivantes :")
        for i, house_name in enumerate(winners):
            print(f"  [{i + 1}] {house_name}")
        while True:
            try:
                choix_utilisateur = input("\nLe Choixpeau vous laisse choisir ! Entrez le numéro de la maison que vous préférez : ")
                choix_index = int(choix_utilisateur) - 1
                if 0 <= choix_index < len(winners):
                    maison_choisie = winners[choix_index]
                    print(f"\n✨ Excellent choix. Le Choixpeau vous accepte dans votre nouvelle maison.")
                    print(f"Votre maison finale est : **{maison_choisie.upper()}** !")
                    break
                else:
                    print(f"❌ Numéro invalide. Veuillez choisir un numéro entre 1 et {len(winners)}.")
            except ValueError:
                print("❌ Entrée invalide. Veuillez entrer un numéro (ex: 1).")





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
                choix = input(f"Votre choix (entrez le numéro 1 à {len(reponses)}): ")
                choix_index = int(choix) - 1
                if 0 <= choix_index < len(reponses):
                    maison_gagnee = maisons_associees[choix_index]
                    houses[maison_gagnee] += 3
                    break
                else:
                    print(f" Numéro invalide. Veuillez choisir un numéro entre 1 et {len(reponses)}.")
            except ValueError:
                print(" Entrée invalide. Veuillez entrer un numéro.")
    return houses


final_scores = assign_house(houses, attributes, questions)

print(final_scores)

