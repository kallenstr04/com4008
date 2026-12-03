import pygame

class Bullet(pygame.sprite.Sprite):        # inheritance, a  bullet is a sprite, so it gets 'kill()' and works with gorups for free     
    def __init__(self, x, y, speed=-400):   #a dafault in pixels per second, negative means up becuase y gets smaller as you go up the screen
        super().__init__() #runs the sprites own setup. Without it gorups dont work
        self.image = pygame.Surface((4, 10)) #This is what the bullet looks like, a 4*10 surface filled white 'Group,draw()' draws this
        self.image.fill((255, 255, 255))  # white
        self.rect = self.image.get_rect(midbottom=(x, y)) #bullets position and size
        self.speed = speed
        self._y = float(self.rect.y)


    def update(self, elapsed, screen_rect):  # moves by speed * time, copies the rounded value into the rect, and if the bullet no longer overlaps the screen, self.kill() removes it from every group its in. Which is what my colleague Kallen code for barriers needs
        self._y += self.speed *elapsed
        self.rect.y = round(self._y)
        if not self.rect.colliderect(screen_rect):
            self.kill()
       