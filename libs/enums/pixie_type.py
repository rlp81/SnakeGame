from enum import Enum

class PixieType(Enum):
    ENVIORNMENT = 0 # Background image
    PLAYER = 1      # Snake
    PLAYER_TAIL = 2 # Snake Tail
    FOOD = 3        # Food