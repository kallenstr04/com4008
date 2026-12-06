import random
import pygame

WIDTH, HEIGHT = 800, 600


class PowerUp(pygame.sprite.Sprite):
    """A small box with an up arrow that falls down the screen."""

    SIZE = 22
    SPEED = 240  # pixels per second

    def __init__(self):
        super().__init__()  # sets up the Sprite part
        self.image = pygame.Surface((self.SIZE, self.SIZE))  # blank square picture
        self.image.fill((30, 30, 30))
        pygame.draw.rect(self.image, (255, 215, 0), self.image.get_rect(), 2)  # gold border
        cx = self.SIZE // 2  # middle of the box
        top = 4
        bottom = self.SIZE - 4
        pygame.draw.polygon(self.image, (0, 255, 0), [(cx, top), (cx - 6, top + 7), (cx + 6, top + 7)])
        pygame.draw.rect(self.image, (0, 255, 0), (cx - 2, top + 7, 4, bottom - top - 7))
        x = random.randint(0, WIDTH - self.SIZE)
        self.rect = self.image.get_rect(topleft=(x, 0))  # starts at the top
        self.y = 0.0  # exact height, kept as a decimal

    def update(self, elapsed, screen_rect):
        self.y += self.SPEED * elapsed  # fall by speed x time
        self.rect.y = int(self.y)
        if self.rect.top > screen_rect.bottom:  # fallen past the bottom
            self.kill()  # remove the power-up so it can't be used twice

    def apply(self, player):  # runs when the player catches the power-up
        player.lives += 1  # give the player an extra life
        self.kill()  # remove the power-up so it can't be used twice

            

    def apply(self, player):  # runs when the player catches the power-up
        player.lives += 1  # give the player an extra life
        self.kill()  # remove the power-up so it can't be used twice        


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Power-up")
    clock = pygame.time.Clock()
    powerups = pygame.sprite.Group()  # holds every power-up on screen
    screen_rect = screen.get_rect()

    running = True
    while running:
        elapsed = clock.tick(60) / 1000  # seconds since last frame

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if random.random() < 0.005:  # about 0.5% chance each frame
            powerups.add(PowerUp())

        powerups.update(elapsed, screen_rect)  # moves them all

        screen.fill((0, 0, 0))
        powerups.draw(screen)  # draws them all
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()