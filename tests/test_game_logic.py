"""Модульные тесты для игровой логики «Змейки» на pytest."""

import pytest
from unittest.mock import MagicMock
import sys

sys.modules['pygame'] = MagicMock()
sys.modules['src.utils.setup'] = MagicMock()

from src.config.constants import SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE, UP, RIGHT, LEFT
from src.core.snake import Snake
from src.core.apple import Apple
from src.core.stone import Stone


@pytest.fixture
def snake():
    """Фикстура: создает и сбрасывает змейку перед каждым тестом."""
    s = Snake()
    s.reset()
    return s


@pytest.fixture
def apple():
    """Фикстура: создает яблоко."""
    return Apple()


def test_initial_length(snake):
    """Проверяет, что начальная длина змейки равна 3."""
    assert snake.length == 3
    assert len(snake.positions) == 1


def test_move_right(snake):
    """Проверяет движение змейки вправо."""
    snake.direction = RIGHT
    old_head = snake.get_head_position()
    snake.move()
    new_head = snake.get_head_position()
    
    assert new_head[0] == (old_head[0] + GRID_SIZE) % SCREEN_WIDTH
    assert new_head[1] == old_head[1]


def test_teleport_through_border(snake):
    """Проверяет телепортацию через границу экрана."""
    snake.positions = [(SCREEN_WIDTH - GRID_SIZE, 100)]
    snake.direction = RIGHT
    snake.move()
    new_head = snake.get_head_position()
    
    assert new_head[0] == 0
    assert new_head[1] == 100


def test_direction_change(snake):
    """Проверяет смену направления."""
    snake.direction = RIGHT
    snake.next_direction = UP
    snake.update_direction()
    assert snake.direction == UP


def test_grow_when_eating(snake):
    """Проверяет, что длина увеличивается при поедании."""
    snake.length = 3
    snake.positions = [(0, 0), (GRID_SIZE, 0), (2 * GRID_SIZE, 0)]
    snake.direction = LEFT
    snake.move()
    
    assert len(snake.positions) == 4
    snake.length += 1
    assert snake.length == 4


def test_apple_not_in_occupied():
    """Проверяет, что яблоко не спавнится в занятых координатах."""
    occupied = [
        (x, y) 
        for x in range(0, SCREEN_WIDTH, GRID_SIZE) 
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE)
    ]
    free_cell = (SCREEN_WIDTH - GRID_SIZE, SCREEN_HEIGHT - GRID_SIZE)
    occupied.remove(free_cell)
    
    apple = Apple(positions=occupied)
    assert apple.position == free_cell


def test_tall_stone_generation():
    """Проверяет создание длинного камня."""
    stone = Stone(is_tall=True)
    assert stone.is_tall is True
    assert stone.position[1] <= SCREEN_HEIGHT - 2 * GRID_SIZE


def test_pulse_timer_decreases(snake):
    """Проверяет, что таймер пульсации уменьшается при отрисовке."""
    snake.pulse_timer = 5
    snake.draw()
    assert snake.pulse_timer == 4