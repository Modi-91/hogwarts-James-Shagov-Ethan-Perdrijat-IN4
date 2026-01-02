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
    team_data=read_json_file(team_data)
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



def golden_snitch_appears():
    nombre_aleatoire = random.randint(1, 6)
    if nombre_aleatoire == 6:
        return True
    else:
        return False


def attempt_goal(attacking_team, defending_team, player_is_seeker=False):
    """
    Simule une tentative de but au Quidditch.
    Modifie directement les dictionnaires d'équipes passés en paramètres.
    """

    # 1. Générer un nombre aléatoire entre 1 et 10
    chance_goal = random.randint(1, 10)

    # Si chance_goal >= 6, le tir est réussi
    if chance_goal >= 6:
        # 2.a. Déterminer le buteur
        if player_is_seeker:
            # On considère que le "main player" est le Seeker (Attrapeur)
            scorer = f"{attacking_team['seeker']} (Seeker)"
        else:
            # On choisit un joueur au hasard dans la liste des joueurs
            scorer = random.choice(attacking_team['players'])

        # 2.b. Mise à jour des scores et compteurs
        attacking_team['score'] += 10
        attacking_team['goals'] += 1

        # 2.c. Affichage du message de succès
        print(f"{scorer} scores a goal for {attacking_team['name']}! (+10 points)")

    else:
        # 3. Échec du tir (attaque bloquée)
        # 3.a. Augmenter le compteur d'attaques bloquées de la défense
        defending_team['blocks'] += 1

        # 3.b. Affichage du message d'échec
        print(f"{defending_team['name']} blocks the attack!")
