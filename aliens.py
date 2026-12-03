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

def make_alien_image(pattern,colour,pixel_size=3):  #turns my patterns inta a picture/surface
    width = len(pattern[0]) * pixel_size   #how many characters in the first row 11x3 33 pixels wide
    height = len(pattern) * pixel_size  #how many rows 8x3 24 pixels tall
    image = pygame.Surface((width,height))  #creating a surface to draw on
    image.set_colorkey((0,0,0))  #makes the black pixels transparent


    for row, line in enumerate(pattern):   #gives us the row number and the string of characters in that row
        for column, character in enumerate(line):   #goes through each character in the string
            if character == "X":
                square = (column * pixel_size, row * pixel_size, pixel_size, pixel_size)  #x,y,width,height of the square 
                pygame.draw.rect(image, colour, square)  #draws a rectangle on the surface at the position of the square

    return image  #hands the finished picture/surface back to the caller




class Invader(pygame.sprite.Sprite):
    def __init__(self, image, position, points):
        super().__init__()
        self.image = image
        self.rect = image.get_rect(topleft=position)
        self.points = points