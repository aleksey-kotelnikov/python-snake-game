from src.config.constants import HIGHSSCORE_FILE

def load_highscore():
    try:
        with open(HIGHSSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_highscore(score):
    with open(HIGHSSCORE_FILE, "w") as f:
        f.write(str(score))