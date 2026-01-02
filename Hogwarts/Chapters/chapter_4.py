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



