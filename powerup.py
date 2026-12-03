import random  
import pygame  

WIDTH, HEIGHT = 800, 600  


class PowerUp:
    """A small box with an up arrow that falls down the screen."""

    SIZE = 22   
    SPEED = 4   

    def __init__(self):
        x = random.randint(0, WIDTH - self.SIZE)  
        self.rect = pygame.Rect(x, 0, self.SIZE, self.SIZE)  # box starts at the very top 

    def update(self):
        self.rect.y += self.SPEED  # move the box down a little each frame

    def off_screen(self):
        return self.rect.top > HEIGHT  # True once the box has fallen past the bottom edge

    def draw(self, screen):
        pygame.draw.rect(screen, (30, 30, 30), self.rect)     
        pygame.draw.rect(screen, (255, 215, 0), self.rect, 2)  
        cx = self.rect.centerx  # the horizontal middle of the box
        top = self.rect.top + 4  
        bottom = self.rect.bottom - 4  
        pygame.draw.polygon(screen, (0, 255, 0), [(cx, top), (cx - 6, top + 7), (cx + 6, top + 7)])
        pygame.draw.rect(screen, (0, 255, 0), (cx - 2, top + 7, 4, bottom - top - 7))


def main():
    pygame.init()  
    screen = pygame.display.set_mode((WIDTH, HEIGHT))  
    pygame.display.set_caption("Power-up")  
    clock = pygame.time.Clock()  # used to keep the game at a steady speed
    powerups = []  # list that holds every power-up currently on screen

    running = True  # the game loop keeps going while this is True
    while running:
        clock.tick(60)  # limit to 60 frames per second

        for event in pygame.event.get():  
            if event.type == pygame.QUIT:  
                running = False  # if so, stop the loop

        if random.random() < 0.0050:  # about a 0.50% chance each frame
            powerups.append(PowerUp())  # drops a brand new power-up

        for p in powerups[:]:  
            p.update()  # make this power-up fall a bit
            if p.off_screen():  # has it left the bottom of the screen?
                powerups.remove(p)  # if so, delete it

        screen.fill((0, 0, 0))  
        for p in powerups:  # go through every power-up
            p.draw(screen)  
        pygame.display.flip()  

    pygame.quit()  


if __name__ == "__main__":  
    main()  
