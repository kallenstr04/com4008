import pygame
import pytest

from Barriers import Obstacle, check_barrier_hits, grid


class FakeBullet(pygame.sprite.Sprite): 
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((4, 10))
        self.rect = self.image.get_rect(topleft=(x, y))


@pytest.fixture
def obstacle():
    return Obstacle(100, 400)  


def test_barrier_has_one_block_for_every_1_in_the_grid(obstacle): 
    ones = sum(row.count(1) for row in grid)
    assert len(obstacle.blocks_group) == ones


def test_bullet_hitting_barrier_removes_blocks_and_bullet(obstacle):  
    bullets = pygame.sprite.Group(FakeBullet(130, 400))
    before = len(obstacle.blocks_group)

    check_barrier_hits(bullets, [obstacle])

    assert len(obstacle.blocks_group) < before
    assert len(bullets) == 0


def test_bullet_that_misses_changes_nothing(obstacle):  
    bullets = pygame.sprite.Group(FakeBullet(10, 10))
    before = len(obstacle.blocks_group)

    check_barrier_hits(bullets, [obstacle])

    assert len(obstacle.blocks_group) == before
    assert len(bullets) == 1


def test_no_bullets_does_not_crash(obstacle): 
    check_barrier_hits(pygame.sprite.Group(), [obstacle])