import pygame # loads pygame library

class Scoreboard: # class for the object
    """Tracks the score and draws it in the top left corner , font size 15."""

    def __init__(self, points_per_alien = 10): 
        self.score = 0 # score starts at 0
        self.points_per_alien = points_per_alien # remember how many points each alien is worth
        self.font = pygame.font.SysFont("arial" , 15) 

    def alien_shot(self):
        self.score += self.points_per_alien # add alien's points onto the scoreboard

    def draw(self , screen): # draws score given on the screen
        text = self.font.render(f"Score: {self.score} ", True, (255, 255, 255 )) # turn score to text
        screen.blit(text, (10 , 10)) # paste text on screen

def main(): # main function which runs program
    pygame.init()
    screen = pygame.display.set_mode((600, 700))
    pygame.display.set_caption("Scoreboard") # Sets the title
    clock = pygame.time.Clock()

    scoreboard = Scoreboard() # makes a scoreboard object  (starts at 0)

    running = True # A switch that keeps the game running while its true
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))   # black screen
        scoreboard.draw(screen)  # the scoreboard
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
