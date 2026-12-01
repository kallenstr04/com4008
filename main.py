import pygame
from Barriers import SCREEN_WIDTH, SCREEN_HEIGHT, BARRIER_WIDTH, Obstacle
pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()

NUM_BARRIERS = 4
barrier_y = SCREEN_HEIGHT - 150
gap = (SCREEN_WIDTH - (NUM_BARRIERS * BARRIER_WIDTH)) // (NUM_BARRIERS + 1)

obstacles = []
for i in range(NUM_BARRIERS):
    barrier_x = gap + i * (BARRIER_WIDTH + gap)
    obstacle = Obstacle(barrier_x, barrier_y)
    obstacles.append(obstacle)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    for obstacle in obstacles:
        obstacle.blocks_group.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()