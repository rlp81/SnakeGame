import pygame
from libs import GameSettings, GameData, Pixie, enums


def reset(gameData: GameData):
    gameData.tick = 0

def game(gameData: GameData):

    myPixie = Pixie(100, 100, 10, 10, pygame.Color(0, 255, 0), enums.PixieType.PLAYER)

    while gameData.playing:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

        pygame.display.flip()
        gameData.screen.fill((0,0,0))
        myPixie.move(1, 0)
        myPixie.update(gameData)

        gameData.tick += 1
        gameData.clock.tick(GameSettings.FRAME_RATE)

    return True

def main():
    pygame.init()
    gameData = GameData(pygame.time.Clock(), pygame.display.set_mode((GameSettings.WIDTH, GameSettings.HEIGHT)))

    while True:
        reset(gameData)
        if not game(gameData):
            break

    pygame.quit()

if __name__ == '__main__':
    main()