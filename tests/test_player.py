import pygame
import pytest 

from player import Bullet 

@pytest.fixture
def screen_rect():
    return pygame.Rect(0, 0, 800, 600)


def test_bullet_moves_up(screen_rect):
    bullet = Bullet(100, 300)

    bullet.update(0.1, screen_rect)

    assert bullet.rect.bottom == 260


def test_enemy_bullet_moves_down(screen_rect):
    bullet = Bullet(100, 100, speed=300)

    bullet.update(0.1, screen_rect)

    assert bullet.rect.bottom == 130

def test_bullet_removed_when_it_touches_the_top(screen_rect):
    bullet = Bullet(100, 40)
    group = pygame.sprite.Group(bullet)

    bullet.update(0.1, screen_rect)

    assert len(group) == 0

def test_bullet_kept_when_one_pixel_on_screen(screen_rect):
    bullet = Bullet(100, 41)
    group = pygame.sprite.Group(bullet)

    bullet.update(0.1, screen_rect)

    assert len(group) == 1