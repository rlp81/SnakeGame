from __future__ import annotations
import pygame, random
from libs import enums, Pixie, GameSettings


class Food(Pixie):
    currentFood: Food | None = None
    def __init__(self, pos_x, pos_y):
        super().__init__(pos_x, pos_y, 10, 10, pygame.Color(255, 0, 0), enums.PixieType.FOOD)
        if Food.currentFood is not None and Food.currentFood.isAlive():
            Food.currentFood.destroy()
        Food.currentFood = self

    @staticmethod
    def needFood():
        if Food.currentFood is None:
            Food.placeFood()
        elif not Food.currentFood.isAlive():
            Food.placeFood()

    @staticmethod
    def placeFood():
        position = pygame.Vector2(random.randrange(0, GameSettings.WIDTH-10, 10), random.randrange(0, GameSettings.HEIGHT-10, 10))
        if Pixie.check_collision_with_raw(position, pygame.Vector2(10, 10)):
            return Food.placeFood()
        Food(position.x, position.y)