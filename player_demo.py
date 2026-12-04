import pygame
from player import Bullet, Player, make_ship_image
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
    player = Player(make_ship_image(), (WIDTH // 2, HEIGHT - 40))  # create a player in the middle of the screen, 40 pixels from the bottom


    running = True
    while running:
        now = pygame.time.get_ticks()  # get the current time in milliseconds
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False 
            elif event.type ==pygame.KEYDOWN and event.key == pygame.K_SPACE:
                bullet = player.shoot(now) # Gives back either a new buller or none if its too soon
                if bullet: #is true for bullet and false for none, so only a real bullet gets added to the group
                    player_bullets.add(bullet)
        keys = pygame.key.get_pressed()
        direction = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1
        player.move(direction, elapsed, screen_rect)  # move the player left or right based on the direction and elapsed time
        player_bullets.update(elapsed, screen_rect)  # update all the bullets in the group


        screen.fill(BACKGROUND)
        player_bullets.draw(screen)  # draw all the bullets in the group
        screen.blit(player.image, player.rect)  # draw the player
        pygame.display.flip()
        elapsed = clock.tick(FPS) / 1000  # convert milliseconds to seconds


    pygame.quit()

if __name__ == '__main__':
    main()

    