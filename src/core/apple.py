"""Модуль класса Apple (яблоко)."""

from random import randint
import pygame as pg
from src.core.game_object import GameObject
from src.config.constants import APPLE_COLOR, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT
from src.utils.setup import screen

class Apple(GameObject):
    """Класс яблока, которое собирает змейка.

    Attributes:
        image (Surface): Изображение яблока.
    """

    def __init__(self, positions: list = None):
        """Инициализирует яблоко.

        Args:
            positions (list, optional): Список занятых координат. По умолчанию None.
        """
        super().__init__(body_color=APPLE_COLOR)
        try:
            self.image = pg.image.load('assets/images/apple.png').convert_alpha()
            new_size = int(GRID_SIZE * 0.8)
            self.image = pg.transform.scale(self.image, (new_size, new_size))
        except FileNotFoundError:
            self.image = pg.Surface((GRID_SIZE, GRID_SIZE))
            self.image.fill(APPLE_COLOR)
        self.randomize_position(positions)

    def draw(self) -> None:
        """Отрисовывает яблоко на игровом поле."""
        x, y = self.position
        rect = self.image.get_rect(center=(x + GRID_SIZE // 2, y + GRID_SIZE // 2))
        screen.blit(self.image, rect)

    def randomize_position(self, positions: list = None) -> None:
        """Устанавливает случайную позицию, избегая занятых клеток.

        Args:
            positions (list, optional): Список занятых координат. По умолчанию None.
        """
        if positions is None:
            positions = [self.position]
        while True:
            x = randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE
            y = randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
            self.position = (x, y)
            if self.position not in positions:
                break