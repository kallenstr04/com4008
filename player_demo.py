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
    alien_bullets = pygame.sprite.Group()  # use the same name as Kon's group, so the hit line will be identical in the real game
    enemy_fire_delay = 1500 #test enemy fires every 1.5 seconds only for testing
    last_enemy_shot = 0
    font = pygame.font.Font(None, 36)  # create a font for displaying lives once, not every frame, None means pygames built in font at size 36


    running = True
    while running:
        now = pygame.time.get_ticks()  # get the current time in milliseconds
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False 
            elif event.type ==pygame.KEYDOWN and event.key == pygame.K_SPACE and not player.is_game_over():
                bullet = player.shoot(now) # Gives back either a new buller or none if its too soon
                if bullet: #is true for bullet and false for none, so only a real bullet gets added to the group
                    player_bullets.add(bullet)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and player.is_game_over():
                 player = Player(make_ship_image(), (WIDTH // 2, HEIGHT - 40))  # reset the player when R is pressed and the game is over
                 player_bullets.empty()  # remove all bullets when the game is reset\
                 alien_bullets.empty()  # remove all alien bullets when the game is reset
                 last_enemy_shot = now  # reset the last enemy shot time when the game is reset

        if not player.is_game_over():
            keys = pygame.key.get_pressed()
            direction = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                direction -= 1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                direction += 1
            player.move(direction, elapsed, screen_rect)  # move the player left or right based on the direction and elapsed time
            player_bullets.update(elapsed, screen_rect)  # update all the bullets in the group

            if now - last_enemy_shot >= enemy_fire_delay:
                alien_bullets.add(Bullet(player.rect.centerx, 20, speed=300, colour=(255, 80, 90)))  # create a bullet at the top of the player, moving downwards
                last_enemy_shot = now  # update the last shot time
            alien_bullets.update(elapsed, screen_rect)  # update all the alien bullets in the group

            if not player.is_protected(now):
                if pygame.sprite.spritecollide(player, alien_bullets, True): #checks the one player sprite against every aline bullet
                    player.lose_life(now)  # lose a life and respawn if possible


        screen.fill(BACKGROUND)
        player_bullets.draw(screen)  # draw all the bullets in the group 
        if not player.is_game_over() and (not player.is_protected(now) or (now // 100) % 2 == 0): # blink the player sprite if protected going on and off every 100 milliseconds
            screen.blit(player.image, player.rect)  # draw the player sprite
        alien_bullets.draw(screen)  # draw all the alien bullets in the group
        lives_text = font.render(f"Lives: {player.lives}", True, (255, 255, 255))  # render the lives text in white, it turns the text into a picture and true makes the edges smooth
        screen.blit(lives_text, (10, 10))  # draw the lives text at the top left corner
        if player.is_game_over():
                    text = font.render("GAME OVER - press R to restart", True, (255, 255, 0))  # render the game over text in yellow
                    screen.blit(text, text.get_rect(center=screen_rect.center))  # draw the game over text in the center of the screen
        pygame.display.flip()
        elapsed = clock.tick(FPS) / 1000  # convert milliseconds to seconds
        

    pygame.quit()

if __name__ == '__main__':
    main()

    