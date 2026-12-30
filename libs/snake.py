import pygame
from typing import TYPE_CHECKING
from libs import Pixie, enums, GameData, SnakeTail, GameSettings


class Snake(Pixie):
    def __init__(self):
        super().__init__(100, 100, 10, 10, pygame.Color(0, 255, 0), enums.PixieType.PLAYER)
        self.speed = 10
        self.direction = pygame.Vector2(0, 0)
        self.length = 1
        self.old_x, self.old_y = self.x, self.y
        self.child: SnakeTail | None = None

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
        new_direction = pygame.Vector2(direction_x, direction_y)
        if self.child is not None and new_direction == -self.direction:
            return
        self.direction = new_direction

    def step(self):
        self.old_x, self.old_y = self.x, self.y
        self.move_in_direction(self.direction, self.speed)

    def check_in_bounds(self):
        if self.x < 0 or self.y < 0 or self.x > GameSettings.WIDTH or self.y > GameSettings.HEIGHT:
            return False
        return True

    def check_mouth(self, gameData: GameData):
        pixie = self.check_collisions()
        if pixie and pixie.type == enums.PixieType.FOOD:
            pixie.destroy()
            gameData.score += 1
            self.add_length()
        elif pixie and pixie.type == enums.PixieType.PLAYER_TAIL:
            gameData.playing = False

    def add_length(self):
        self.length += 1
        self.add_tail()

    def add_tail(self):
        if self.child is None:
            self.child = SnakeTail(self)
        else:
            self.child.add_tail()

    def update(self, gameData: GameData):
        if gameData.tick % 10 == 0:
            self.step()
            if not self.check_in_bounds():
                gameData.playing = False

        self.check_mouth(gameData)
        self.draw(gameData.screen)

    def get_old_position(self):
        return pygame.Vector2(self.old_x, self.old_y)
