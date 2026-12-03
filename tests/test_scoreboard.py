import pygame
import pytest
from scoreboard import Scoreboard


@pytest.fixture
def scoreboard():
    pygame.init() # fonts need pygame started
    return Scoreboard() # a fresh scoreboard for each test


def test_score_starts_at_zero(scoreboard): # normal
    assert scoreboard.score == 0


def test_shoot_one_alien(scoreboard): # normal
    scoreboard.alien_shot(30)
    assert scoreboard.score == 30


def test_three_aliens_add_up(scoreboard): # normal
    scoreboard.alien_shot(30)
    scoreboard.alien_shot(20)
    scoreboard.alien_shot(10)
    assert scoreboard.score == 60


def test_zero_points_changes_nothing(scoreboard): # boundary
    scoreboard.alien_shot(0)
    assert scoreboard.score == 0


def test_negative_points_ignored(scoreboard): # failure/edge
    scoreboard.alien_shot(30)
    scoreboard.alien_shot(-10)
    assert scoreboard.score == 30
