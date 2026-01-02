from universe import character
from universe.house import *
from data import *
import json

from utils.input_utils import read_json_file


def is_player(house):
    final_house = display_winning_house(houses_)
    if house==final_house:
        return True
    else:
        return False

def create_team(house, team_data, is_player=False, player=None):
    data=read_json_file("data/teams_quidditch.json")
    house_data=data[house]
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