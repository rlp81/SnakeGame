import pygame

class Text:
    def __init__(self, font: pygame.font.Font, text: str, position: pygame.Vector2, color: pygame.Color | None = None):
        self.text = text
        self.font = font
        if color is None:
            color = pygame.Color(255,255,255)
        self.surface = font.render(self.text, True, color)
        self.position = position
        self.color = color
        self.rect = self.surface.get_rect(center=(self.position.x, self.position.y))

    def draw(self, screen: pygame.Surface):
        screen.blit(self.surface, self.rect)

    def update(self, screen: pygame.Surface, text: str):
        self.text = text
        self.surface = self.font.render(self.text, True, self.color)
        self.rect = self.surface.get_rect(center=(self.position.x, self.position.y))
        self.draw(screen)
