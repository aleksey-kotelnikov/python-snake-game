from constants import HIGHSSCORE_FILE

def load_highscore():
    """Загружает рекорд из файла. Если файла нет — возвращает 0."""
    try:
        with open(HIGHSSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_highscore(score):
    """Сохраняет рекорд в файл."""
    with open(HIGHSSCORE_FILE, "w") as f:
        f.write(str(score))