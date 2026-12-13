"""Модуль системы частиц для визуальных эффектов."""

import pygame as pg
from random import uniform, randint
from src.config.constants import GRID_SIZE

class Particle:
    """Одна частица (маленький квадратик).

    Attributes:
        x (float): Координата X.
        y (float): Координата Y.
        lifetime (int): Оставшееся время жизни в кадрах.
    """

    def __init__(self, x: float, y: float, color: tuple = (255, 0, 0)):
        """Инициализирует частицу.

        Args:
            x (float): Начальная координата X.
            y (float): Начальная координата Y.
            color (tuple, optional): Цвет частицы. По умолчанию красный.
        """
        self.x = x
        self.y = y
        self.vx = uniform(-4, 4)
        self.vy = uniform(-4, 4)
        self.lifetime = 20
        self.color = color
        self.size = randint(2, 5)

    def update(self) -> None:
        """Обновляет позицию и уменьшает время жизни."""
        self.x += self.vx
        self.y += self.vy
        self.lifetime -= 1

    def draw(self, screen: pg.Surface) -> None:
        """Отрисовывает частицу на экране.

        Args:
            screen (pg.Surface): Экран для отрисовки.
        """
        if self.lifetime > 0:
            rect = pg.Rect(self.x, self.y, self.size, self.size)
            pg.draw.rect(screen, self.color, rect)


class ParticleSystem:
    """Система, управляющая всеми частицами на экране."""

    def __init__(self):
        """Инициализирует пустой список частиц."""
        self.particles = []

    def emit(self, x: float, y: float, color: tuple = (255, 0, 0)) -> None:
        """Создает взрыв из частиц в заданной точке.

        Args:
            x (float): Координата X центра взрыва.
            y (float): Координата Y центра взрыва.
            color (tuple, optional): Цвет частиц. По умолчанию красный.
        """
        center_x = x + GRID_SIZE // 2
        center_y = y + GRID_SIZE // 2
        for _ in range(15):
            self.particles.append(Particle(center_x, center_y, color))

    def update_and_draw(self, screen: pg.Surface) -> None:
        """Обновляет и отрисовывает все частицы, удаляя мертвые.

        Args:
            screen (pg.Surface): Экран для отрисовки.
        """
        for particle in self.particles[:]:
            particle.update()
            particle.draw(screen)
            if particle.lifetime <= 0:
                self.particles.remove(particle)