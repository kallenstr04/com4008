import pygame
import pytest
import random

from aliens import AlienBullet,FleetController, Invader, create_fleet  #brings my code from aliens.py into this file so I can test it


@pytest.fixture  #tells pytest this makes something the tests can use
def screen_rect():
    return pygame.Rect(0, 0, 500, 500)  #a rectangle that represents the screen size for testing movement


@pytest.fixture
def image():
    return pygame.Surface((30, 24))  #a simple surface to use as the alien image for testing


def test_fleet_has_one_invader_per_row_and_column(image):
    row_designs = [(image, 30), (image, 20), (image, 10)]  #3 rows of aliens with different point values
    fleet = create_fleet(row_designs, columns=5, origin=(0, 0), gap=(10, 10))  #create a fleet with 5 columns and 3 rows start at 0 with 10 pixel gaps
    assert len(fleet) == 15  #3 rows * 5 columns = 15 aliens in the fleet if not then the test fails


def test_each_row_gets_its_own_points(image):
    row_designs = [(image, 30), (image, 10)]  #top row worth 30, bottom row worth 10
    fleet = create_fleet(row_designs, columns=2, origin=(0, 0), gap=(10, 10))  #2 rows x 2 columns = 4 aliens

    top_row = []
    bottom_row = []
    for invader in fleet:  #go through every alien
        if invader.rect.y == 0:  #top row starts at y 0
            top_row.append(invader.points)
        if invader.rect.y == 34:  #second row, 24 tall + 10 gap = 34
            bottom_row.append(invader.points)

    assert top_row == [30, 30]  #both top aliens should be worth 30
    assert bottom_row == [10, 10]  #both bottom aliens should be worth 10


def test_fleet_moves_right_away_from_edge(image, screen_rect):  #normal
    invader = Invader(image, (100, 80), 10)  #create a single alien at x=100, y=80
    fleet = FleetController(pygame.sprite.Group(invader), speed=70, drop=18)  #create a fleet controller with that alien, speed 70 pixels per second, drop 18 pixels when it hits the edge

    fleet.update(elapsed=1.0, screen_rect=screen_rect)  #simulate 1 second of time passing

    assert invader.rect.x == 170  #the alien should have moved right by 70 pixels (100 + 70 = 170)
    assert invader.rect.y == 80  #didnt drop down yet, still at y=80


def test_fleet_reverses_and_drops_at_right_edge(image, screen_rect):  #boundry
    invader = Invader(image, (460, 80), 10)  #create a single alien at x=460, y=80
    fleet = FleetController(pygame.sprite.Group(invader), speed=70, drop=18)  #create a fleet controller with that alien, speed 70 pixels per second, drop
    fleet.update(elapsed=1.0, screen_rect=screen_rect)  #simulate 1 second of time passing

    assert fleet.direction == -1  #the fleet should have reversed direction to left
    assert invader.rect.y == 98  #the alien should have dropped down by 18 pixels (80 + 18 = 98)
    assert invader.rect.x == 460  #the alien should not have moved horizontally since it hit the edge


def test_fleet_reverses_at_left_edge(image, screen_rect):  #boundary
    invader = Invader(image, (10, 80), 10)
    fleet = FleetController(pygame.sprite.Group(invader), speed=70, drop=18)
    fleet.direction = -1  #start it going left

    fleet.update(elapsed=1.0, screen_rect=screen_rect)

    assert fleet.direction == 1
    assert invader.rect.y == 98


def test_fleet_still_turns_when_outside_invader_is_shot(image, screen_rect):  #boundary
    inner = Invader(image, (400, 80), 10)
    outer = Invader(image, (460, 80), 10)
    fleet = FleetController(pygame.sprite.Group(inner, outer),speed=50, drop=18 ,speed_step=0)
    outer.kill()  #pretend the player shot the outside one

    fleet.update(elapsed=1.0, screen_rect=screen_rect)

    #the inner alien has room now so it keeps going right
    assert fleet.direction == 1
    assert inner.rect.x == 450


def test_empty_fleet_does_not_crash(screen_rect):  #failure
    fleet = FleetController(pygame.sprite.Group())  #a fleet with no aliens in it, like when they have all been shot
    fleet.update(elapsed=1.0, screen_rect=screen_rect)  #if this crashes the test fails
    assert fleet.fire(pygame.Surface((4, 12))) is None  #no aliens so nobody fires


def test_bullet_moves_down(screen_rect):  #normal
    bullet = AlienBullet(pygame.Surface((4, 12)), midtop=(100, 100), speed=250)  #a 4x12 bullet starting at y 100
    bullet.update(elapsed=0.1, screen_rect=screen_rect)  #0.1 of a second passes
    assert bullet.rect.top == 125  #250 x 0.1 = 25 pixels down so 100 + 25 = 125


def test_bullet_removed_when_off_screen(screen_rect):  #boundary
    bullets = pygame.sprite.Group()
    bullet = AlienBullet(pygame.Surface((4, 12)), midtop=(100, 495), speed=250)  #starts right at the bottom of the 500 screen
    bullets.add(bullet)

    bullet.update(elapsed=1.0, screen_rect=screen_rect)  #1 second later its way past the bottom

    assert len(bullets) == 0  #it should have killed itself so the group is empty

def test_fire_comes_from_lowest_alien_in_column(image):  #normal
    top = Invader(image, (100, 50), 30)  #an alien at the top of the column
    bottom = Invader(image, (100, 100), 10)  #an alien under it in the same column
    fleet = FleetController(pygame.sprite.Group(top, bottom))
    random.seed(1)  #makes the random pick the same every time so the test always does the same thing

    bullet = fleet.fire(pygame.Surface((4, 12)))

    assert bullet.rect.top == bottom.rect.bottom  #bullet starts at the bottom of the lower alien
    assert bullet.rect.centerx == bottom.rect.centerx  #and in the middle of it

def test_speed_goes_up_when_invaders_are_shot(image):  #normal
    invaders = pygame.sprite.Group(Invader(image, (0, 0), 10), Invader(image, (50, 0), 10))  #2 aliens
    fleet = FleetController(invaders, speed=30, speed_step=6)
    invaders.sprites()[0].kill()  #shoot one of them

    fleet.update_speed()

    assert fleet.speed == 36  #30 + 1 shot x 6 = 36


def test_speed_does_not_go_past_max(image):  #boundary
    invaders = pygame.sprite.Group()
    for i in range(10):  #make 10 aliens in a row
        invaders.add(Invader(image, (i * 40, 0), 10))
    fleet = FleetController(invaders, speed=30, speed_step=100, max_speed=200)
    for invader in invaders.sprites()[:9]:  #shoot 9 of them
        invader.kill()

    fleet.update_speed()

    assert fleet.speed == 200  #30 + 9 x 100 would be 930 but it stops at the max of 200
