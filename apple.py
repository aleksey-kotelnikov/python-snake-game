from random import randint
import pygame as pg

from game_object import GameObject
from constants import APPLE_COLOR, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT
from setup import screen


class Apple(GameObject):
    """Класс яблока, которое собирает змейка."""
    
    def __init__(self, positions=None):
        """Инициализирует яблоко и задает ему случайную позицию."""
        super().__init__(body_color=APPLE_COLOR)
        
        try:
            self.image = pg.image.load('images/apple.png').convert_alpha()
            self.image = pg.transform.scale(self.image, (GRID_SIZE, GRID_SIZE))
        except FileNotFoundError:
            self.image = pg.Surface((GRID_SIZE, GRID_SIZE))
            self.image.fill(APPLE_COLOR)

        self.randomize_position(positions)

    def draw(self):
        """Отрисовывает яблоко на игровом поле."""
        screen.blit(self.image, self.position)

    def randomize_position(self, positions=None):
        """Устанавливает случайную позицию, избегая занятых клеток."""
        if positions is None:
            positions = [self.position]

        while True:
            x = randint(0, (SCREEN_WIDTH // GRID_SIZE) - 1) * GRID_SIZE
            y = randint(0, (SCREEN_HEIGHT // GRID_SIZE) - 1) * GRID_SIZE
            self.position = (x, y)
            if self.position not in positions:
                break