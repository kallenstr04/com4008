import pygame
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BLOCK_SIZE = 3

class Block(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((BLOCK_SIZE, BLOCK_SIZE))
        self.image.fill((0,255,0))
        self.rect = self.image.get_rect(topleft=(x, y))

grid = [
[0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
[0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
[0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0],
[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1],
[1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1],
[1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1]]

BARRIER_WIDTH = len(grid[0]) * BLOCK_SIZE

class Obstacle:
    def __init__(self,x,y):
        self.blocks_group = pygame.sprite.Group()
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                if grid[row][column] == 1:
                    pos_x = x + column * BLOCK_SIZE
                    pos_y = y + row * BLOCK_SIZE
                    self.blocks_group.add(Block(pos_x, pos_y))

# This section of code below is meant to allow the barriers to be chipped away when hit by a laser.

def check_barrier_hits(lasers, obstacles):
    for laser in lasers:
        for obstacle in obstacles:
            hits = pygame.sprite.spritecollide(laser, obstacle.blocks_group, True)
            if hits:
                laser.kill()
                break

# added code to main.py which allowed the barriers to spwan 4 of them and space them out evenly across the screen.
# Code from main.py:

#NUM_BARRIERS = 4
#barrier_y = SCREEN_HEIGHT - 150
#gap = (SCREEN_WIDTH - (NUM_BARRIERS * BARRIER_WIDTH)) // (NUM_BARRIERS + 1)

#obstacles = []
#for i in range(NUM_BARRIERS):
#    barrier_x = gap + i * (BARRIER_WIDTH + gap)
#    obstacle = Obstacle(barrier_x, barrier_y)
#    obstacles.append(obstacle)

#running = True