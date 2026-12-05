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


WIDTH = 800  #width of the game window
HEIGHT = 600  #height of the game window
FPS = 60  #frames per second
BACKGROUND = (0, 0, 0)  #black background
ALIEN_SHOTS_PER_SECOND = 0.9  #how many shots the aliens fire a second on average, was 1.2 but that felt like too many


def main():  #all game code goes in here
    pygame.init()  #starts pygame
    screen = pygame.display.set_mode((WIDTH, HEIGHT))  #creates the game window
    pygame.display.set_caption("Space Invaders")  #sets the title of the window
    clock = pygame.time.Clock()  #creates a clock to control the frame rate
    screen_rect = screen.get_rect()  #the screen as a rect so the fleet knows where the edges are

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

    running = True  #sets the game to running
    elapsed = 0.0  #time since the last frame, 0 for the very first frame
    while running:  #game loop
        for event in pygame.event.get():  #checks everything that happened (keys, mouse, closing)
            if event.type == pygame.QUIT:  #clicked the X
                running = False

            #TEST ONLY click an alien to kill it, until adrians bullets are joined in
            if event.type == pygame.MOUSEBUTTONDOWN:  #a mouse click happened
                for invader in invaders:  #check every alien
                    if invader.rect.collidepoint(event.pos):  #was the click inside this alien
                        invader.kill()  #takes it out of the group so its not drawn or moved anymore

        fleet.update(elapsed, screen_rect)  #move the fleet

        #random shooting, times by elapsed so its the same speed on any computer
        if random.random() < ALIEN_SHOTS_PER_SECOND * elapsed:
            bullet = fleet.fire(alien_bullet_image)  #ask the fleet for a bullet
            if bullet is not None:  #None means no aliens left
                alien_bullets.add(bullet)

        alien_bullets.update(elapsed, screen_rect)  #moves every bullet down

        screen.fill(BACKGROUND)  #wipe the screen black
        invaders.draw(screen)  #the group draws all 55 aliens in one go
        alien_bullets.draw(screen)  #draw the bullets
        pygame.display.flip()  #show what we drew
        elapsed = clock.tick(FPS) / 1000  #waits so it runs at 60 fps and gives back the seconds since the last frame

    pygame.quit()  #close pygame properly


if __name__ == "__main__":  #only starts if main.py is run directly, not imported
    main()  #run the game
