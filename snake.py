from game_object import GameObject
from constants import (
    SNAKE_COLOR, RIGHT, GRID_SIZE,
    SCREEN_WIDTH, SCREEN_HEIGHT, BOARD_BACKGROUND_COLOR
)


class Snake(GameObject):
    def __init__(self):
        super().__init__()
        self.reset()

    def reset(self):
        pass

    def update_direction(self):
        pass

    def draw(self):
        pass

    def get_head_position(self):
        pass

    def move(self):
        pass