import pygame
from .text import Text

class GameData:
    def __init__(self, clock: pygame.time.Clock, screen: pygame.Surface):
        self.clock = clock
        self.screen = screen
        self.tick = 0
        self.playing = True
        self.score = 0
        self.score_label: Text | None = None