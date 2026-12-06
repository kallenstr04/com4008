import pygame
import pytest 

from player import Bullet, Player

@pytest.fixture
def screen_rect():
    return pygame.Rect(0, 0, 800, 600)

@pytest.fixture
def player():
    return Player(pygame.Surface((40, 30)), (400, 560))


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


def test_player_moves_left(player, screen_rect):
    player.move(-1, 0.1, screen_rect)

    assert player.rect.x == 350


def test_player_moves_right(player, screen_rect):
    player.move(1, 0.1, screen_rect)

    assert player.rect.x == 410


def test_player_stays_still_with_no_direction(player, screen_rect):
    player.move(0, 0.1, screen_rect)

    assert player.rect.x == 380


def test_player_stops_at_left_edge(screen_rect):
    player = Player(pygame.Surface((40, 30)), (20, 560))

    player.move(-1, 1.0, screen_rect)

    assert player.rect.left == 0


def test_player_stops_at_right_edge(screen_rect):
    player = Player(pygame.Surface((40, 30)), (780, 560))

    player.move(1, 1.0, screen_rect)

    assert player.rect.right == 800


def test_player_moves_back_straight_away_after_edge(screen_rect):
    player = Player(pygame.Surface((40, 30)), (20, 560))
    player.move(-1, 1.0, screen_rect)

    player.move(1, 0.1, screen_rect)

    assert player.rect.x == 30


def test_first_shot_is_allowed_straight_away(player):
    bullet = player.shoot(0)

    assert bullet is not None


def test_bullet_starts_at_the_ship_nose(player):
    bullet = player.shoot(0)

    assert bullet.rect.midbottom == player.rect.midtop


def test_second_shot_too_soon_gives_no_bullet(player):
    player.shoot(0)

    bullet = player.shoot(100)

    assert bullet is None


@pytest.mark.parametrize(
    "second_time, expected",
    [(399, False), (400, True), (1000, True)],
    ids=["1ms too soon", "exactly at delay", "long after"],

)
def test_shot_delay_boundary(player, second_time, expected):
    player.shoot(0)

    assert player.can_shoot(second_time) == expected


def test_player_starts_with_3_lives(player):
    assert player.lives == 3


def test_losing_a_life_goes_from_3_to_2_and_respawns(player, screen_rect):
    player.move(-1, 1.0, screen_rect)

    player.lose_life(1000)

    assert player.lives == 2
    assert player.rect.center == (400, 560)


def test_no_life_lost_while_protected(player):
    player.lose_life(1000)

    lost = player.lose_life(1500)

    assert lost is False
    assert player.lives == 2


def test_life_can_be_lost_again_when_protection_ends(player):
    player.lose_life(1000)

    player.lose_life(3000)

    assert player.lives == 1


def test_game_over_at_0_lives(player):
    player.lose_life(0)
    player.lose_life(5000)
    player.lose_life(10000)

    assert player.lives == 0
    assert player.is_game_over()


def test_lives_never_go_below_0(player):
    player.lose_life(0)
    player.lose_life(5000)
    player.lose_life(10000)

    lost = player.lose_life(20000)

    assert lost is False
    assert player.lives == 0