"""Вспомогательные утилиты.

Содержит функции для работы с файлом рекордов.
"""

from src.config.constants import HIGHSSCORE_FILE

def load_highscore() -> int:
    """Загружает рекорд из файла.

    Returns:
        int: Лучший результат. Возвращает 0, если файл не найден или поврежден.
    """
    try:
        with open(HIGHSSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_highscore(score: int) -> None:
    """Сохраняет новый рекорд в файл.

    Args:
        score (int): Новый рекорд для сохранения.
    """
    with open(HIGHSSCORE_FILE, "w") as f:
        f.write(str(score))