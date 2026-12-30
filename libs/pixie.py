from __future__ import annotations

from tkinter.messagebox import RETRY

import pygame
from libs.enums import PixieType
from libs import GameData


class Pixie(pygame.sprite.Sprite):
    pixie_count = 0
    pixies: dict[int, Pixie] = {}

    def __init__(self, x, y, size_x, size_y, color: pygame.Color, type: PixieType):
        super().__init__()
        self.x = x
        self.y = y
        self.image = pygame.Surface((size_x, size_y))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.type = type
        self.living = True
        self.pixieId = Pixie.pixie_count
        Pixie.pixie_count += 1
        Pixie.pixies[self.pixieId] = self

    def draw(self, screen: pygame.Surface):
        screen.blit(self.image, self.rect)

    def update(self, gameData: GameData):
        self.draw(gameData.screen)

    def get_position(self):
        return pygame.Vector2(self.x, self.y)

    def set_position(self, pos_x, pos_y):
        self.x = pos_x
        self.y = pos_y
        self.rect.topleft = (pos_x, pos_y)

    def move(self, pos_x, pos_y):
        self.x += pos_x
        self.y += pos_y
        self.rect.topleft = (self.x, self.y)

    def move_in_direction(self, direction: pygame.Vector2, distance: float):
        vector = direction * distance
        self.move(vector.x, vector.y)

    def destroy(self):
        self.living = False
        self.kill()
        Pixie.pixies.pop(self.pixieId)

    def isAlive(self):
        return self.living

    def check_collisions(self):
        for pixie in Pixie.pixies.values():
            if pixie.rect.colliderect(self.rect) and pixie != self and pixie.type != PixieType.ENVIORNMENT:
                return pixie

    @staticmethod
    def update_all_pixies(gameData: GameData):
        for pixie in list(Pixie.pixies.values()):
            if pixie.isAlive():
                pixie.update(gameData)

    @staticmethod
    def check_collision_with_raw(position: pygame.Vector2, size: pygame.Vector2):
        rect = pygame.Rect(position.x, position.y, size.x, size.y)
        for pixie in Pixie.pixies.values():
            if pixie.rect.colliderect(rect) and pixie.type != PixieType.ENVIORNMENT:
                return Pixie

        return None


