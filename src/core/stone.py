"""Модуль класса Stone (препятствие)."""

from random import randint
import pygame as pg
from src.core.game_object import GameObject
from src.config.constants import STONE_COLOR, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT
from src.utils.setup import screen

class Stone(GameObject):
    """Класс каменного препятствия (башни).

    Attributes:
        is_tall (bool): Является ли башня высокой (на 2 клетки).
        image (Surface): Изображение камня.
    """

    def __init__(self, positions=None, is_tall=False):
        """Инициализирует камень.

        Args:
            positions (list, optional): Список занятых координат.
            is_tall (bool, optional): Флаг высокой башни. По умолчанию False.
        """
        super().__init__(body_color=STONE_COLOR)
        self.is_tall = is_tall
        
        try:
            original_img = pg.image.load('assets/images/stone.png').convert_alpha()
            if self.is_tall:
                self.image = pg.transform.scale(original_img, (GRID_SIZE, GRID_SIZE * 2))
            else:
                self.image = pg.transform.scale(original_img, (GRID_SIZE, GRID_SIZE))
        except FileNotFoundError:
            self.image = pg.Surface((GRID_SIZE, GRID_SIZE * 2 if self.is_tall else GRID_SIZE))
            self.image.fill(STONE_COLOR)

        self.randomize_position(positions)

    def draw(self):
        """Отрисовывает камень на игровом поле."""
        x, y = self.position
        screen.blit(self.image, (x, y))

    def randomize_position(self, positions=None):
        """Задает случайную позицию, избегая занятых клеток.

        Args:
            positions (list, optional): Список занятых координат.
        """
        if positions is None:
            positions = [self.position]

        while True:
            x = randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE
            y = randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 2) * GRID_SIZE
            self.position = (x, y)
            if self.position not in positions:
                break