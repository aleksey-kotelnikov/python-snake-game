"""Модуль класса Snake (змейка).

Управляет логикой движения, роста и отрисовки змейки.
"""

import pygame as pg
from src.core.game_object import GameObject
from src.config.constants import (
    SNAKE_COLOR, RIGHT, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, 
    BOARD_BACKGROUND_COLOR, UP, DOWN, LEFT
)
from src.utils.setup import screen

class Snake(GameObject):
    """Класс змейки.

    Attributes:
        positions (list): Список координат всех сегментов змейки.
        length (int): Текущая длина змейки.
        direction (tuple): Текущее направление движения.
        progress (float): Прогресс движения (для плавной анимации).
    """

    def __init__(self):
        """Инициализирует змейку и загружает спрайты."""
        super().__init__(body_color=SNAKE_COLOR)
        try:
            self.head_img = pg.transform.scale(pg.image.load('assets/images/snake_head.png'), (GRID_SIZE, GRID_SIZE))
            self.body_img = pg.transform.scale(pg.image.load('assets/images/snake_body.png'), (GRID_SIZE, GRID_SIZE))
            self.tail_img = pg.transform.scale(pg.image.load('assets/images/snake_tail.png'), (GRID_SIZE, GRID_SIZE))
        except FileNotFoundError:
            self.head_img = pg.Surface((GRID_SIZE, GRID_SIZE))
            self.head_img.fill(SNAKE_COLOR)
            self.body_img = self.head_img.copy()
            self.tail_img = self.head_img.copy()
        self.reset()

    def reset(self) -> None:
        """Сбрасывает змейку в начальное состояние."""
        self.positions = [self.position]
        self.length = 3
        self.direction = RIGHT
        self.next_direction = None
        self.last = None
        self.progress = 0.0
        self.pulse_timer = 0

    def update_direction(self) -> None:
        """Обновляет текущее направление на основе отложенного."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def draw(self) -> None:
        """Отрисовывает змейку с плавным смещением и поворотами."""
        if self.last:
            self.draw_cell(self.last, BOARD_BACKGROUND_COLOR, draw_border=False)

        if self.pulse_timer > 0:
            self.pulse_timer -= 1

        for i, pos in enumerate(self.positions):
            img = self.body_img
            
            if i == 0:
                img = self.head_img
                angle = self._get_angle(self.direction)
                if self.pulse_timer > 0:
                    img = pg.transform.scale(img, (int(GRID_SIZE * 1.15), int(GRID_SIZE * 1.15)))
            elif i == len(self.positions) - 1 and self.length > 1:
                img = self.tail_img
                prev_pos = self.positions[i - 1]
                dx = prev_pos[0] - pos[0]
                dy = prev_pos[1] - pos[1]
                tail_dir = (dx // GRID_SIZE, dy // GRID_SIZE)
                angle = self._get_angle(tail_dir)
            else:
                prev_pos = self.positions[i - 1]
                dx = prev_pos[0] - pos[0]
                dy = prev_pos[1] - pos[1]
                angle = 0 if dx != 0 else 90

            img = pg.transform.rotate(img, angle)
            x, y = pos
            
            offset_x = 0
            offset_y = 0
            
            if i == 0:
                offset_x = self.direction[0] * GRID_SIZE * self.progress
                offset_y = self.direction[1] * GRID_SIZE * self.progress
            else:
                target_pos = self.positions[i - 1]
                start_pos = pos
                if abs(target_pos[0] - start_pos[0]) > GRID_SIZE or abs(target_pos[1] - start_pos[1]) > GRID_SIZE:
                    offset_x = 0
                    offset_y = 0
                else:
                    offset_x = (target_pos[0] - start_pos[0]) * self.progress
                    offset_y = (target_pos[1] - start_pos[1]) * self.progress

            rect = img.get_rect(center=(x + GRID_SIZE // 2 + offset_x, y + GRID_SIZE // 2 + offset_y))
            screen.blit(img, rect)

    def _get_angle(self, direction: tuple) -> int:
        """Возвращает угол поворота для картинки.

        Args:
            direction (tuple): Вектор направления (dx, dy).

        Returns:
            int: Угол в градусах.
        """
        if direction == RIGHT: return 0
        if direction == LEFT: return 180
        if direction == UP: return 90
        if direction == DOWN: return 270
        return 0

    def get_head_position(self) -> tuple:
        """Возвращает координаты головы змейки.

        Returns:
            tuple: Координаты (x, y).
        """
        return self.positions[0]

    def move(self) -> None:
        """Перемещает змейку на одну клетку вперед."""
        head_x, head_y = self.positions[0]
        delta_x, delta_y = self.direction
        
        new_x = (head_x + delta_x * GRID_SIZE) % SCREEN_WIDTH
        new_y = (head_y + delta_y * GRID_SIZE) % SCREEN_HEIGHT
        new_head = (new_x, new_y)
        
        self.positions.insert(0, new_head)
        
        if len(self.positions) > self.length:
            self.last = self.positions.pop()
        else:
            self.last = None