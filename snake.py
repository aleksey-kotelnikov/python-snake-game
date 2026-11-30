from game_object import GameObject
from constants import (
    SNAKE_COLOR, RIGHT, GRID_SIZE,
    SCREEN_WIDTH, SCREEN_HEIGHT, BOARD_BACKGROUND_COLOR
)


class Snake(GameObject):
    """Класс змейки, управляемой игроком."""
    
    def __init__(self):
        """Инициализирует змейку и сбрасывает ее в начальное состояние."""
        super().__init__(body_color=SNAKE_COLOR)
        self.reset()

    def reset(self):
        """Сбрасывает змейку в центр."""
        self.positions = [self.position]
        self.length = 1
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def update_direction(self):
        """Обновляет текущее направление движения на основе ввода."""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def draw(self):
        """Отрисовывает змейку."""
        if self.last:
            self.draw_cell(
                self.last,
                BOARD_BACKGROUND_COLOR,
                draw_border=False
            )

        for position in self.positions:
            self.draw_cell(position)

    def get_head_position(self):
        """Возвращает координаты головы змейки."""
        return self.positions[0]

    def move(self):
        """Обновляет позицию змейки."""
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