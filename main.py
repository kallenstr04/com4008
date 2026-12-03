import pygame

from aliens import Invader, SQUID_PATTERN, make_alien_image

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

squid_image = make_alien_image(SQUID_PATTERN, (255, 80, 200))  # pink squid to test it

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    screen.blit(squid_image, (100, 100))  # draw it at x=100, y=100
    pygame.display.flip()
    clock.tick(60)

pygame.quit()