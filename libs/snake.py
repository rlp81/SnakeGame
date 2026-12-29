import pygame
from libs import Pixie, enums, GameData


class Snake(Pixie):
    def __init__(self):
        super().__init__(100, 100, 10, 10, pygame.Color(0, 255, 0), enums.PixieType.PLAYER)
        self.speed = 10
        self.direction = pygame.Vector2(0, 0)
        self.length = 1

    def handle_key(self, key: int):
        if key in (pygame.K_UP, pygame.K_w):
            self.turn(0, -1)
        if key in (pygame.K_DOWN, pygame.K_s):
            self.turn(0, 1)
        if key in (pygame.K_LEFT, pygame.K_a):
            self.turn(-1, 0)
        if key in (pygame.K_RIGHT, pygame.K_d):
            self.turn(1, 0)

    def turn(self, direction_x, direction_y):
        self.direction = pygame.Vector2(direction_x, direction_y)

    def step(self):
        self.move_in_direction(self.direction, self.speed)

    def update(self, gameData: GameData):
        if gameData.tick % 10 == 0:
            self.step()

        self.draw(gameData.screen)
