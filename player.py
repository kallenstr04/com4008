import pygame

class Bullet(pygame.sprite.Sprite):        # inheritance, a  bullet is a sprite, so it gets 'kill()' and works with gorups for free     
    def __init__(self, x, y, speed=-400, colour=(255, 255, 255)):   #a dafault in pixels per second, negative means up becuase y gets smaller as you go up the screen
        super().__init__() #runs the sprites own setup. Without it gorups dont work
        self.image = pygame.Surface((4, 10)) #This is what the bullet looks like, a 4*10 surface filled white 'Group,draw()' draws this
        self.image.fill(colour) 
        self.rect = self.image.get_rect(midbottom=(x, y)) #bullets position and size
        self.speed = speed
        self._y = float(self.rect.y)


    def update(self, elapsed, screen_rect):  # moves by speed * time, copies the rounded value into the rect, and if the bullet no longer overlaps the screen, self.kill() removes it from every group its in. Which is what my colleague Kallen code for barriers needs
        self._y += self.speed *elapsed
        self.rect.y = round(self._y)
        if not self.rect.colliderect(screen_rect):
            self.kill()


def make_ship_image():
    image = pygame.Surface((40,30), pygame.SRCALPHA)  # transparent surface
    ship_shape = [(20, 0), (40, 30), (20, 22), (0, 30)]  # a triangle with a notch in the bottom
    pygame.draw.polygon(image, (0, 200, 255), ship_shape)  # blue
    pygame.draw.rect(image, (255, 150, 0), (17,20, 6, 6))  # orange cockpit
    return image       


class Player(pygame.sprite.Sprite): #Player is a sprite
    def __init__(self, image, centre, speed=300): # runs once when the player is created
        super().__init__() #sets up the sprite part
        self.image = image #stores the picture so it can be drawn
        self.rect = self.image.get_rect(center=centre)
        self.speed = speed
        self._x = float(self.rect.x) # keeps the exact left/right position 
        self.shot_delay = 400 # milliseconds between shots
        self.last_shot_time = -self.shot_delay  # so the player can shoot immediately
        self.start_centre = centre #remember where the ship started so it can be reset there after a life is lost
        self.lives = 3  # number of lives the player has requirement for FR-P8
        self.protection_time = 2000  # milliseconds of protection after respawning
        self.protected_until = 0  # time until which the player is protected which means the player isnt protected at the start of the game, so protected_until is 0

    def move(self, direction, elapsed, screen_rect): #moves the player left or right by speed *time
        self._x += direction * self.speed *elapsed
        self.rect.x = round(self._x)
        self.rect.clamp_ip(screen_rect)
        self._x = float(self.rect.x)  # keep the exact position in sync with the rect


    def can_shoot(self, now):
        return now - self.last_shot_time >= self.shot_delay

    def shoot(self, now):
        if not self.can_shoot(now):
            return None
        self.last_shot_time = now
        return Bullet(self.rect.centerx, self.rect.top)  # create a bullet at the top of the player

    def is_protected(self, now):
        return now < self.protected_until

    def lose_life(self, now):
        if self.is_protected(now) or self.lives <= 0:
            return False  # cannot lose a life if protected or no lives left
        self.lives -= 1 
        if self.lives > 0:
            self.respawn(now)
        return True  # life was lost

    def respawn(self,now):
        self.rect.center = self.start_centre
        self._x = float(self.rect.x)
        self.protected_until = now + self.protection_time  # set the time until which the player is protected

    def is_game_over(self):
        return self.lives <= 0  # game is over if no lives left
