from universe import character
from universe.house import *
from random import randint

from utils.input_utils import read_json_file


def is_player(house):
    final_house = display_winning_house(houses_)
    if house==final_house:
        return True
    else:
        return False

def create_team(house, team_data, is_player=False, player=None):
    team_data=read_json_file("data/teams_quidditch.json")
    house_data=team_data[house]
    players=house_data["players"]
    if not is_player:
         pass
    else:
        new_players=[]
        blaze=character["First Name"]+" "+character["Last Name"]
        blaze+=" (Seeker)"
        new_players.append(blaze)
        for player in players:
            if player != blaze:
                new_players.append(player)
        players=new_players

    team={
        'name': house,
        'score': 0,
        'has_scored': 0,
        'has_stopped': 0,
        'caught_snitch': False,
        'players': players
    }
    return team

def attempt_goal(attacking_team, defending_team, player_is_seeker=False):
    chance_goal=randint(1,10)
    if chance_goal>=6:
        attacking_team['has_scored']+=10
        attacking_team['has_scored']+=1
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


def quidditch_match(mon_personage, houses):
    # 1. Charger les données en utilisant ta fonction spécifique
    teams_data = read_json_file('teams_quidditch.json')
    player_house = mon_personage['house']

    opponents_list = []
    for h in teams_data.keys():
        if h != player_house:
            opponents_list.append(h)

    opposing_house = random.choice(opponents_list)
    player_team = create_team(player_house, teams_data)
    opposing_team = create_team(opposing_house, teams_data)
    display_team(player_house, player_team)
    print("")
    display_team(opposing_house, opposing_team)
    print("\nYour role is Seeker!")
    round_num = 1
    snitch_caught = False
    while round_num <= 20 and snitch_caught == False:
        print("\n--- Round " + str(round_num) + " ---")
        attempt_goal(player_team, opposing_team, True)
        attempt_goal(opposing_team, player_team, False)
        display_score(player_team, opposing_team)
        if golden_snitch_appears():
            winner_dict = catch_golden_snitch(player_team, opposing_team)
            print("\n*** THE GOLDEN SNITCH HAS BEEN CAUGHT BY " + str(winner_dict['name']).upper() + "! ***")
            snitch_caught = True
        if snitch_caught == False:
            input("Press Enter to move on to the next round...")
            round_num = round_num + 1
    print("\n--- FINAL SCORE ---")
    display_score(player_team, opposing_team)
    final_winner = ""
    if player_team['score'] > opposing_team['score']:
        print("Outcome: You win!")
        final_winner = player_house
    elif opposing_team['score'] > player_team['score']:
        print("Outcome: You lose!")
        final_winner = opposing_house
    else:
        print("Outcome: It's a tie!")
    if final_winner != "":
        update_house_points(houses, final_winner, 500)
        print("The house " + str(final_winner) + " earns 500 points!")


