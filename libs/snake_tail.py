from __future__ import annotations
from typing import TYPE_CHECKING
import pygame
from libs import Pixie, enums, GameData

if TYPE_CHECKING:
    from libs import Snake


class SnakeTail(Pixie):
    def __init__(self, parent: Snake | SnakeTail):
        super().__init__(-100, -100, 10, 10, pygame.Color(0, 255, 0), enums.PixieType.PLAYER_TAIL)
        self.old_x, self.old_y = parent.get_old_position()
        self.parent = parent
        self.child: SnakeTail | None = None

    def update(self, gameData: GameData):
        if self.parent.get_old_position() != self.get_position():
            self.old_x = self.x
            self.old_y = self.y
            new_position = self.parent.get_old_position()
            self.set_position(new_position.x, new_position.y)
        self.draw(gameData.screen)

    def add_tail(self):
        if self.child is None:
            self.child = SnakeTail(self)
        else:
            self.child.add_tail()

    def get_old_position(self):
        return pygame.Vector2(self.old_x, self.old_y)

