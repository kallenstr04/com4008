import pygame
import pytest

from aliens import Invader, create_fleet  #brings my code from aliens.py into this file so I can test it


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
