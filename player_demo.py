import pygame
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND = (0, 0, 0)  # black

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH,HEIGHT))
    pygame.display.set_caption('Player demo')
    clock = pygame.time.Clock()


    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False 


        screen.fill(BACKGROUND)
        pygame.display.flip()
        clock.tick(FPS)


    pygame.quit()

if __name__ == '__main__':
    main()

    