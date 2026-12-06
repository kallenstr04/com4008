import random  #for the random alien shooting
import pygame  #the game library


from aliens import (
    CRAB_PATTERN,
    OCTOPUS_PATTERN,
    SQUID_PATTERN,
    FleetController,
    create_fleet,
    make_alien_image,
)
from player import Player, make_ship_image  #adrians player and ship picture
from scoreboard import Scoreboard  #mateis score in the top left
from powerup import PowerUp  #mateis power-up that gives an extra life
from Barriers import BARRIER_WIDTH, Obstacle, check_barrier_hits  #kallens barriers


WIDTH = 800  #width of the game window
HEIGHT = 600  #height of the game window
FPS = 60  #frames per second
BACKGROUND = (0, 0, 0)  #black background
ALIEN_SHOTS_PER_SECOND = 0.9  #how many shots the aliens fire a second on average, was 1.2 but that felt like too many
POWERUPS_PER_SECOND = 0.08  #about one power-up every 12 seconds on average
NUM_BARRIERS = 4  #how many barriers kallen spaces out across the screen


def make_barriers():  #kallens code from his main.py, 4 barriers spaced out evenly 150 pixels up from the bottom
    barrier_y = HEIGHT - 150
    gap = (WIDTH - (NUM_BARRIERS * BARRIER_WIDTH)) // (NUM_BARRIERS + 1)  #same size gap between every barrier and the edges
    obstacles = []
    for i in range(NUM_BARRIERS):
        barrier_x = gap + i * (BARRIER_WIDTH + gap)
        obstacles.append(Obstacle(barrier_x, barrier_y))
    return obstacles


def run_game(screen, clock):  #plays one game, gives back True if the player pressed R to play again
    screen_rect = screen.get_rect()  #the screen as a rect so the fleet knows where the edges are
    font = pygame.font.SysFont("arial", 15)  #same font as mateis scoreboard for the lives
    big_font = pygame.font.SysFont("arial", 30)  #bigger font for game over

    squid_image = make_alien_image(SQUID_PATTERN, (255, 80, 200))  #creates the squid alien image
    crab_image = make_alien_image(CRAB_PATTERN, (200, 255, 80))  #creates the crab alien image
    octopus_image = make_alien_image(OCTOPUS_PATTERN, (80, 200, 255))  #creates the octopus alien image
    alien_bullet_image = pygame.Surface((4, 12))  #a thin bullet 4 wide 12 tall
    alien_bullet_image.fill((255, 255, 255))  #make it white

    row_designs = [
        (squid_image, 30),  #top row is squids, each one worth 30 points
        (crab_image, 20),  #2 rows of crabs worth 20 points
        (crab_image, 20),
        (octopus_image, 10),  #2 rows of octopus worth 10 points at the bottom
        (octopus_image, 10),
    ]

    invaders = create_fleet(row_designs, columns=11, origin=(60, 60), gap=(15, 15))  #5 rows of aliens, 11 columns, starting at (60, 60) with a gap of (15, 15) between them so 55 aliens
    fleet = FleetController(invaders)  #the controller that moves the whole fleet
    alien_bullets = pygame.sprite.Group()  #holds all the alien bullets on screen

    player = Player(make_ship_image(), (WIDTH // 2, HEIGHT - 40))  #adrians ship in the middle, 40 pixels up from the bottom
    player_bullets = pygame.sprite.Group()  #holds all the players bullets on screen
    scoreboard = Scoreboard()  #starts at 0, has to be made after pygame.init() because it uses a font
    powerups = pygame.sprite.Group()  #holds the falling power-ups
    obstacles = make_barriers()  #kallens 4 barriers

    message = ""  #empty while playing, says game over or you win at the end
    elapsed = 0.0  #time since the last frame, 0 for the very first frame
    while True:  #game loop
        now = pygame.time.get_ticks()  #time in milliseconds, the player needs it for the shot delay
        for event in pygame.event.get():  #checks everything that happened (keys, mouse, closing)
            if event.type == pygame.QUIT:  #clicked the X
                return False  #dont play again, close the game

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and not message:  #space to shoot, only while playing
                bullet = player.shoot(now)  #gives back a bullet, or None if its too soon after the last one
                if bullet is not None:
                    player_bullets.add(bullet)

            if event.type == pygame.KEYDOWN and event.key == pygame.K_r and message:  #R to restart once the game has ended
                return True  #play again

        if not message:  #only move things while the game is still going
            keys = pygame.key.get_pressed()  #which keys are being held down
            direction = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:  #left arrow or A
                direction -= 1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:  #right arrow or D
                direction += 1
            player.move(direction, elapsed, screen_rect)  #move the ship, it stops at the edges by itself
            player_bullets.update(elapsed, screen_rect)  #moves the players bullets up

            fleet.update(elapsed, screen_rect)  #move the fleet

            #random shooting, times by elapsed so its the same speed on any computer
            if random.random() < ALIEN_SHOTS_PER_SECOND * elapsed:
                bullet = fleet.fire(alien_bullet_image)  #ask the fleet for a bullet
                if bullet is not None:  #None means no aliens left
                    alien_bullets.add(bullet)

            alien_bullets.update(elapsed, screen_rect)  #moves every bullet down

            #power-ups drop at random the same way the aliens shoot
            if random.random() < POWERUPS_PER_SECOND * elapsed:
                powerups.add(PowerUp())
            powerups.update(elapsed, screen_rect)  #makes them fall

            #player bullets hitting aliens, the True True means both the alien and the bullet get removed
            hits = pygame.sprite.groupcollide(invaders, player_bullets, True, True)
            for invader in hits:  #every alien that got hit this frame
                scoreboard.alien_shot(invader.points)  #add that aliens points (30, 20 or 10) to the score

            #both kinds of bullet chip kallens barriers
            check_barrier_hits(player_bullets, obstacles)
            check_barrier_hits(alien_bullets, obstacles)

            #aliens that reach a barrier eat through it
            for obstacle in obstacles:
                pygame.sprite.groupcollide(invaders, obstacle.blocks_group, False, True)

            #alien bullets hitting the player, adrians lose_life() does nothing while hes flashing after a respawn
            if pygame.sprite.spritecollide(player, alien_bullets, True):
                player.lose_life(now)

            #catching a power-up gives a life
            for powerup in pygame.sprite.spritecollide(player, powerups, False):
                powerup.apply(player)

            #how the game ends
            if player.is_game_over():  #no lives left
                message = "GAME OVER - press R to play again"
            for invader in invaders:
                if invader.rect.bottom >= player.rect.top:  #the aliens got down to the player
                    message = "GAME OVER - the aliens landed - press R to play again"
            if not invaders:  #every alien has been shot
                message = "YOU WIN - press R to play again"

        screen.fill(BACKGROUND)  #wipe the screen black
        for obstacle in obstacles:
            obstacle.blocks_group.draw(screen)  #draw kallens barriers
        invaders.draw(screen)  #the group draws all the aliens in one go
        alien_bullets.draw(screen)  #draw the bullets
        player_bullets.draw(screen)  #draw the players bullets
        powerups.draw(screen)  #draw the power-ups
        if not player.is_protected(now) or (now // 100) % 2 == 0:  #adrians flashing, the ship blinks every 100 ms while its protected
            screen.blit(player.image, player.rect)  #draw the ship
        scoreboard.draw(screen)  #draw the score in the top left
        lives_text = font.render(f"Lives: {player.lives}", True, (255, 255, 255))  #turn the lives into a picture
        screen.blit(lives_text, (WIDTH - lives_text.get_width() - 10, 10))  #top right corner
        if message:
            text = big_font.render(message, True, (255, 255, 0))  #yellow writing
            screen.blit(text, text.get_rect(center=screen_rect.center))  #in the middle of the screen
        pygame.display.flip()  #show what we drew
        elapsed = clock.tick(FPS) / 1000  #waits so it runs at 60 fps and gives back the seconds since the last frame


def main():  #starts pygame and keeps playing games until the window is closed
    pygame.init()  #starts pygame
    screen = pygame.display.set_mode((WIDTH, HEIGHT))  #creates the game window
    pygame.display.set_caption("Space Invaders")  #sets the title of the window
    clock = pygame.time.Clock()  #creates a clock to control the frame rate

    while run_game(screen, clock):  #run_game gives back True when R is pressed so it starts a new game
        pass

    pygame.quit()  #close pygame properly


if __name__ == "__main__":  #only starts if main.py is run directly, not imported
    main()  #run the game
