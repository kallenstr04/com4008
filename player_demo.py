import pygame
from player import Bullet
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND = (0, 0, 0)  # black

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH,HEIGHT))
    pygame.display.set_caption('Player demo')
    clock = pygame.time.Clock() 
    screen_rect = screen.get_rect()
    player_bullets = pygame.sprite.Group()  # a group to hold all the bullets, so we can update and draw them all at once
    elapsed = 0


    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False 
            elif event.type ==pygame.KEYDOWN and event.key == pygame.K_SPACE:
                player_bullets.add(Bullet(WIDTH // 2, HEIGHT - 40))

        player_bullets.update(elapsed, screen_rect)  # update all the bullets in the group


        screen.fill(BACKGROUND)
        player_bullets.draw(screen)  # draw all the bullets in the group
        pygame.display.flip()
        elapsed = clock.tick(FPS) / 1000  # convert milliseconds to seconds


    pygame.quit()

if __name__ == '__main__':
    main()

    