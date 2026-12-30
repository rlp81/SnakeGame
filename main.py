import pygame
from libs import GameSettings, GameData, Pixie, enums, Food, Text
from libs.snake import Snake


def reset(gameData: GameData, font: pygame.font.Font):
    gameData.tick = 0
    Pixie.pixies = {}
    Food.currentFood = None
    Pixie.pixie_count = 0
    gameData.playing = True
    gameData.score = 0
    gameData.score_label = Text(font, "Score: 0", pygame.Vector2(350, 10))
    player = Snake()
    return player

def game(gameData: GameData, player: Snake):

    while gameData.playing:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                player.handle_key(event.key)

        Food.needFood()
        pygame.display.flip()
        gameData.screen.fill((0,0,0))

        Pixie.update_all_pixies(gameData)
        gameData.score_label.update(gameData.screen, "Score: " + str(gameData.score))

        gameData.tick += 1
        gameData.clock.tick(GameSettings.FRAME_RATE)

    return True

def main():
    pygame.init()
    font = pygame.font.SysFont("comicsans", 20)
    gameData = GameData(pygame.time.Clock(), pygame.display.set_mode((GameSettings.WIDTH, GameSettings.HEIGHT)))

    while True:
        player = reset(gameData, font)
        if not game(gameData, player):
            break

    pygame.quit()

if __name__ == '__main__':
    main()