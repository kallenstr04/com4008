import pygame
import pytest
from powerup import PowerUp


class FakePlayer:  # a pretend player with lives, so the test doesn't need Adrian's code
    def __init__(self):
        self.lives = 3


@pytest.fixture
def screen_rect():
    return pygame.Rect(0, 0, 800, 600)  # a pretend screen so no window opens


@pytest.fixture
def player():
    return FakePlayer()  # a fresh player for each test


def test_powerup_falls_down(screen_rect):  # normal
    powerup = PowerUp()
    powerup.update(0.5, screen_rect)  # 240 px/s for 0.5 s = 120 px
    assert powerup.rect.y == 120


def test_powerup_removed_off_the_bottom(screen_rect):  # boundary
    powerups = pygame.sprite.Group(PowerUp())
    powerups.update(3.0, screen_rect)  # 240 x 3 = 720, past the 600 bottom
    assert len(powerups) == 0


def test_powerup_still_there_above_the_bottom(screen_rect):  # boundary
    powerups = pygame.sprite.Group(PowerUp())
    powerups.update(2.0, screen_rect)  # 240 x 2 = 480, still on screen
    assert len(powerups) == 1


def test_apply_gives_one_extra_life(player):  # normal
    powerup = PowerUp()
    powerup.apply(player)
    assert player.lives == 4


def test_apply_removes_the_powerup(player):  # failure/edge: can't be used twice
    powerups = pygame.sprite.Group(PowerUp())
    for powerup in powerups.sprites():
        powerup.apply(player)
    assert len(powerups) == 0
