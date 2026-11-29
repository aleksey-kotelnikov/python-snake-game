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
        pass

    def draw(self):
        pass

    def get_head_position(self):
        pass

    def move(self):
        pass