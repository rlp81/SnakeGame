import pygame

class GameData:
    def __init__(self, clock: pygame.time.Clock, screen: pygame.Surface):
        self.clock = clock
        self.screen = screen
        self.tick = 0
        self.playing = True