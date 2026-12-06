import random

import pygame

#Each alien is drawn from a small grid X = a coloured square . = empty.
#All three are 11 wide and 8 tall so the columns line up.
SQUID_PATTERN = [
    "....XXX....",
    "..XXXXXXX..",
    ".XX.XXX.XX.",
    ".XXXXXXXXX.",
    "...X...X...",
    "..X.XXX.X..",
    ".X.......X.",
    "X.........X",
]

CRAB_PATTERN = [
    "...X...X...",
    "....XXX....",
    "..XXXXXXX..",
    ".X.XXXXX.X.",
    ".XXXXXXXXX.",
    "..XXX.XXX..",
    ".X.......X.",
    "..X.....X..",
]

OCTOPUS_PATTERN = [
    "...XXXXX...",
    ".XXXXXXXXX.",
    "XXX..X..XXX",
    "XXXXXXXXXXX",
    ".XXX...XXX.",
    "..X.XXX.X..",
    ".X.......X.",
    "X.X.....X.X",
]


#now we make the patterns into images/surfaces and create the surface to draw them on.
def make_alien_image(pattern, colour, pixel_size=3):  #turns my patterns inta a picture/surface
    width = len(pattern[0]) * pixel_size  #how many characters in the first row 11x3 33 pixels wide
    height = len(pattern) * pixel_size  #how many rows 8x3 24 pixels tall
    image = pygame.Surface((width, height))  #creating a surface to draw on
    image.set_colorkey((0, 0, 0))  #makes the black pixels transparent

    for row, line in enumerate(pattern):  #gives us the row number and the string of characters in that row
        for column, character in enumerate(line):  #goes through each character in the string
            if character == "X":
                square = (column * pixel_size, row * pixel_size, pixel_size, pixel_size)  #x,y,width,height of the square
                pygame.draw.rect(image, colour, square)  #draws a rectangle on the surface at the position of the square

    return image  #hands the finished picture/surface back to the caller


class Invader(pygame.sprite.Sprite):  #one alien, its a sprite so it can go in a group
    def __init__(self, image, position, points):
        super().__init__()  #sets up the sprite part so groups can use it
        self.image = image  #the picture/surface of the alien from make_alien_image
        self.rect = image.get_rect(topleft=position)  #the rectangle that defines the alien's position and size
        self.points = points  #the number of points the alien is worth


class AlienBullet(pygame.sprite.Sprite):  #this is the bullet that shoots down at the player
    def __init__(self,image,midtop, speed=250):
        super().__init__()  #sets up the sprite part so groups can use it 
        self.image = image  # the picture of the bullet
        self.rect = image.get_rect(midtop=midtop)  #the top middle of the bullet goes at midtop so it comes out the bottom of the alien
        self.speed = speed  #pixels per second
        self._y = float(self.rect.y)  #exact y position the rect can only hold whole pixels

    def update(self,elapsed, screen_rect):  #called every frame to move bullet
        self._y += self.speed * elapsed  #move it down
        self.rect.y = round(self._y)  #puts the rounded number into the rect to get drawn there

        if not self.rect.colliderect(screen_rect):  #if the bullet isnt on the screen anymore
            self.kill() 


def create_fleet(row_designs, columns, origin, gap):  #builds a whole grid of aliens
    fleet = pygame.sprite.Group()  #empty group to hold all the aliens
    origin_x, origin_y = origin  #where the top left alien will start
    gap_x, gap_y = gap  #space between aliens in x and y direction

    for row, (image, points) in enumerate(row_designs):  #goes through each row design
        for column in range(columns):  #goes through each column
            x = origin_x + column * (image.get_width() + gap_x)  #calculate the x position
            y = origin_y + row * (image.get_height() + gap_y)  #calculate the y position
            fleet.add(Invader(image, (x, y), points))  #adds a new Invader to the fleet at the calculated position
    return fleet


class FleetController:  #it controls the movement of the whole fleet of aliens
    def __init__(self, invaders, speed=30, drop=15, speed_step=6, max_speed=400):
        self.invaders = invaders  #the group of aliens to control
        self.start_speed = speed  #the speed at the start so we can add to it later
        self.speed = speed  #how fast the fleet moves right now
        self.drop = drop  #how far the fleet drops down when it hits the edge
        self.speed_step = speed_step  #extra speed for every alien shot
        self.max_speed = max_speed  #the fastest it can go so its still playable
        self.start_count = len(invaders)  #how many aliens there were at the start
        self.direction = 1  #1 means moving right, -1 means moving left
        self._remainder = 0.0  #leftover bit of pixel from last frame

    def update_speed(self):  #the fewer aliens left the faster they go
        shot = self.start_count - len(self.invaders)  #how many have been shot so far
        self.speed = min(self.start_speed + shot * self.speed_step, self.max_speed)  #add speed for each one shot but never go past max

    def update(self, elapsed, screen_rect):  #called every frame to move the fleet
        if not self.invaders:  #no aliens left, an empty group counts as false
            return  #stop here because min() and max() crash on an empty group
        self.update_speed()  #work out the new speed before moving
        exact_change = self.direction * self.speed * elapsed + self._remainder  #how much the fleet should move this frame
        movement = int(exact_change)  #whole pixels to move
        self._remainder = exact_change - movement  #store the leftover fraction for next frame
        left = min(invader.rect.left for invader in self.invaders)  #leftmost alien
        right = max(invader.rect.right for invader in self.invaders)  #rightmost alien

        if left + movement < screen_rect.left or right + movement > screen_rect.right:  #if the fleet would go off the screen
            self.direction *= -1  #reverse direction
            self._remainder = 0.0  #reset the remainder since we are changing direction
            for invader in self.invaders:  #move every alien down
                invader.rect.y += self.drop
        else:
            for invader in self.invaders:  #move each alien by the calculated movement
                invader.rect.x += movement

    def fire(self, bullet_image):  #makes an alien shoot a bullet
        if not self.invaders:  #no aliens left so nobody can shoot
            return None  #give back nothing

        #pick a random alien, then swap it for the lowest one in its column
        #so the bullet doesnt come out through the other aliens
        shooter = random.choice(self.invaders.sprites())
        for invader in self.invaders:  #check every alien
            if invader.rect.x == shooter.rect.x and invader.rect.bottom > shooter.rect.bottom:  #same column but lower down
                shooter = invader  #this one is lower so it shoots instead

        return AlienBullet(bullet_image, shooter.rect.midbottom)  #bullet comes out the bottom middle of the lowest alien