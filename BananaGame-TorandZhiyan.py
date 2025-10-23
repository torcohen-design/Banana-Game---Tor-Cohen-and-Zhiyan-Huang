

import math
import random

def bananabid(my_player_number, my_bananas, monkey_position, opponent_bananas, past_bid_list, turn_number):
    if opponent_bananas == 0: 
        return 1

    if monkey_position == -2: 
        if opponent_bananas < my_bananas: 
            return my_bananas
        else: 
            return 0

    if monkey_position == -1: 
        if my_bananas > 30: 
            return random.randint(11, 21)
        else: 
            return math.ceil(my_bananas/2)

    if monkey_position == 0: 
        if my_bananas > 60: 
            return random.randint(21, 51)
        else: 
            return math.ceil(my_bananas/2)
    if monkey_position == 1: 
        if my_bananas > 70: 
            return random.randint(51, 61)
        else: 
            return math.ceil(my_bananas/2)
    if monkey_position == 2: 
        if opponent_bananas < my_bananas: 
            return opponent_bananas + 1
        else: 
            return my_bananas