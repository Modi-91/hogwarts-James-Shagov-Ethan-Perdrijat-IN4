from universe.house import *
from Hogwarts.utils.input_utils import *
from data import *
import json

def is_player(house):
    final_house = display_winning_house(houses_)
    if house==final_house:
        return True
    else:
        return False

def create_team(house, team_data, is_player=False, player=None):
    data = read_json_file("data/teams_quidditch.json")
    for teams in data:
        if teams==house:

    team={
        'name': house,
        'score': 0,
        'has_scored': 0,
        'has_stopped': 0,
        'caught_snitch': False,

    }