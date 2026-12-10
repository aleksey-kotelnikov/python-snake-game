"""Константы игры «Змейка»: размеры, цвета, направления, скорость."""

# Размеры экрана и сетки
SCREEN_WIDTH: int = 1000
SCREEN_HEIGHT: int = 800
GRID_SIZE: int = 50
GRID_WIDTH: int = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT: int = SCREEN_HEIGHT // GRID_SIZE
SCREEN_CENTER: tuple[int, int] = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

# Направления движения (смещение по x, y)
UP: tuple[int, int] = (0, -1)
DOWN: tuple[int, int] = (0, 1)
LEFT: tuple[int, int] = (-1, 0)
RIGHT: tuple[int, int] = (1, 0)

# Цвета в формате RGB
BOARD_BACKGROUND_COLOR: tuple[int, int, int] = (0, 0, 0)
BORDER_COLOR: tuple[int, int, int] = (93, 216, 228)
APPLE_COLOR: tuple[int, int, int] = (255, 0, 0)
SNAKE_COLOR: tuple[int, int, int] = (0, 255, 0)
DEFAULT_COLOR: tuple[int, int, int] = (255, 0, 255)
STONE_COLOR: tuple[int, int, int] = (128, 128, 128)

# Скорость игры (кадров в секунду)
SPEED: int = 15

# Цвет текста score
TEXT_COLOR: tuple[int, int, int] = (255, 255, 255)
# Размер шрифта
FONT_SIZE: int = 24
# Имя файла для рекорда
HIGHSSCORE_FILE: str = "highscore.txt"

# Настройки сложности (Количество камней, Максимальная скорость)
DIFFICULTY_EASY = {"stones": 0, "max_speed": 25}
DIFFICULTY_NORMAL = {"stones": 2, "max_speed": 35}
DIFFICULTY_HARD = {"stones": 5, "max_speed": 50}

THEMES = {
    "classic": {
        "name": "Classic (Black)",
        "bg": (0, 0, 0),
        "grid": (20, 20, 20),
        "text": (255, 255, 255)
    },
    "matrix": {
        "name": "Matrix (Green)",
        "bg": (0, 15, 0),
        "grid": (0, 40, 0),
        "text": (0, 255, 0)
    },
    "retro": {
        "name": "Retro Blue",
        "bg": (10, 10, 30),
        "grid": (30, 30, 60),
        "text": (200, 200, 255)
    }
}