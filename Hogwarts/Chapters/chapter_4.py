from random import random
from Hogwarts.universe.house import *
from Hogwarts.universe.character import *
from Hogwarts.utils.input_utils import *


def is_player(house):
    final_house = display_winning_house(houses_)
    if house==final_house:
        return True
    else:
        return False


def create_team(house_name, character):
    # Chemin corrigé pour être relatif à la racine du projet
    team_data = read_json_file("data/teams_quidditch.json")
    if not team_data or house_name not in team_data:
        print(f"Erreur : Données pour {house_name} introuvables.")
        return None

    house_info = team_data[house_name]
    players = list(house_info["players"])  # Copie de la liste

    # On insère le joueur comme Attrapeur (Seeker)
    player_name = f"{character['First Name']} {character['Last Name']} (Seeker)"
    # On remplace le dernier joueur par le personnage
    players[-1] = player_name

    return {
        'name': house_name,
        'score': 0,
        'has_stopped': 0,
        'players': players,
        'caught_snitch': False
    }

def attempt_goal(attacking_team, defending_team, character, player_is_seeker=False):
    chance_goal=random.randint(1,10)
    if chance_goal>=6:
        attacking_team['score']+=10
        attacking_team['score']+=1
        if player_is_seeker:
            scorer = character["First Name"]+" "+character["Last Name"]
        else:
            scorer = random.choice(attacking_team['players'])
        print(scorer," scores a goal for ", attacking_team['name'])
    else:
        defending_team['has_stopped']+=1
        print(defending_team['name']," blocks the attack!")

def golden_snitch_appears():
    nombre_aleatoire = random.randint(1, 6)
    if nombre_aleatoire == 6:
        return True
    else:
        return False

def catch_golden_snitch(e1, e2):
    winner = random.choice([e1, e2])
    winner['score'] += 150
    winner['caught_snitch'] = True

    return winner


def display_score(e1, e2):
    print("Current score:")
    equipes = [e1, e2]
    for equipe in equipes:
        ligne = "→ " + equipe['name'] + ": " + str(equipe['score']) + " points"
        print(ligne)


def display_team(house, team):
    print(house + " team:")
    for player in team['players']:
        print("- " + str(player))


def quidditch_match(character, houses):
    print("\n--- WELCOME TO THE QUIDDITCH PITCH ---")
    player_house = character.get("House")

    if not player_house:
        print("You don't have a house yet! The match cannot start.")
        return

    # Chargement des adversaires
    teams_data = read_json_file('data/teams_quidditch.json')
    opponents = [h for h in teams_data.keys() if h != player_house]
    opposing_house = random.choice(opponents)

    player_team = create_team(player_house, character)
    opposing_team = create_team(opposing_house, character)

    print(f"\nMatch: {player_house} vs {opposing_house}!")

    round_num = 1
    snitch_caught = False

    while round_num <= 10 and not snitch_caught:
        print(f"\nRound {round_num}")
        attempt_goal(player_team, opposing_team, character, True)
        attempt_goal(opposing_team, player_team, character, False)
        if random.randint(1, 10) == 10:
            winner_team = random.choice([player_team, opposing_team])
            winner_team['score'] += 150
            winner_team['caught_snitch'] = True
            print(f"\n*** THE SNITCH WAS CAUGHT BY {winner_team['name'].upper()}! ***")
            snitch_caught = True

        if not snitch_caught:
            input("Press Enter for next round...")
            round_num += 1

    print("\n--- FINAL SCORE ---")
    print(f"{player_team['name']}: {player_team['score']}")
    print(f"{opposing_team['name']}: {opposing_team['score']}")

    if player_team['score'] > opposing_team['score']:
        print("Victory! You earn 500 points for your house.")
        update_house_points(houses, player_house, 500)
    else:
        print(f"Defeat... {opposing_house} wins the match.")


def start_chapter_4_quidditch(mon_personage, houses):
    quidditch_match(mon_personage, houses)
    print("\nEnd of Chapter 4 — What an incredible performance on the field!")
    display_winning_house(houses_)
    display_character(mon_personage)

