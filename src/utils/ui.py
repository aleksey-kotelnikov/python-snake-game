"""Модуль пользовательского интерфейса.

Содержит функции для отрисовки меню, экранов паузы, смерти, 
а также эффектов (тряска экрана).
"""

import pygame as pg
import random
from src.utils.setup import screen
from src.config.constants import SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE, THEMES

current_theme = THEMES["classic"]
"""dict: Текущая выбранная тема оформления."""

def draw_background():
    """Отрисовывает фон и сетку в соответствии с текущей темой."""
    screen.fill(current_theme["bg"])
    for x in range(0, SCREEN_WIDTH, GRID_SIZE):
        pg.draw.line(screen, current_theme["grid"], (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
        pg.draw.line(screen, current_theme["grid"], (0, y), (SCREEN_WIDTH, y))

def show_start_screen() -> str:
    """Отображает главное меню и ожидает выбора игрока.

    Позволяет выбрать сложность (1, 2, 3) и переключить тему (T).

    Returns:
        str: Строка с выбранным уровнем сложности ("easy", "normal", "hard").
    """
    global current_theme
    
    try:
        pg.mixer.music.load('assets/sounds/bg_music.ogg')
        pg.mixer.music.set_volume(0.4)
        pg.mixer.music.play(-1)
    except FileNotFoundError:
        pass

    title_font = pg.font.SysFont('arial', 100, bold=True)
    text_font = pg.font.SysFont('arial', 30)
    selected_theme_key = "classic"
    
    while True:
        theme = THEMES[selected_theme_key]
        screen.fill(theme["bg"])
        
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pg.draw.line(screen, theme["grid"], (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pg.draw.line(screen, theme["grid"], (0, y), (SCREEN_WIDTH, y))
            
        title = title_font.render("SNAKE GAME", True, (0, 255, 0))
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 6)))
        
        inst = text_font.render("Press 1, 2, 3 for difficulty", True, theme["text"])
        screen.blit(inst, inst.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3)))
        
        easy = text_font.render("1 - EASY", True, (0, 255, 0))
        normal = text_font.render("2 - NORMAL", True, (255, 255, 0))
        hard = text_font.render("3 - HARD", True, (255, 50, 50))
        
        screen.blit(easy, easy.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 50)))
        screen.blit(normal, normal.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 100)))
        screen.blit(hard, hard.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 150)))
        
        theme_text = text_font.render(f"Press T to change theme: {theme['name']}", True, (255, 255, 255))
        screen.blit(theme_text, theme_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150)))
        
        pg.display.update()
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                raise SystemExit
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_t:
                    keys = list(THEMES.keys())
                    current_idx = keys.index(selected_theme_key)
                    selected_theme_key = keys[(current_idx + 1) % len(keys)]
                if event.key == pg.K_1:
                    current_theme = THEMES[selected_theme_key]
                    return "easy"
                if event.key == pg.K_2:
                    current_theme = THEMES[selected_theme_key]
                    return "normal"
                if event.key == pg.K_3:
                    current_theme = THEMES[selected_theme_key]
                    return "hard"

def show_game_over(score: int) -> None:
    """Отображает экран поражения (Game Over).

    Args:
        score (int): Итоговый счет игрока.
    """
    overlay = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    game_over_font = pg.font.Font(None, 100)
    text_str = "💀 GAME OVER 💀"
    
    shadow_surf = game_over_font.render(text_str, True, (0, 0, 0))
    shadow_rect = shadow_surf.get_rect(center=(SCREEN_WIDTH // 2 + 5, SCREEN_HEIGHT // 2 - 40 + 5))
    screen.blit(shadow_surf, shadow_rect)
    
    text_surf = game_over_font.render(text_str, True, (255, 50, 50))
    text_rect = text_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
    screen.blit(text_surf, text_rect)

    score_str = f"Your Score: {score}"
    score_surf = game_over_font.render(score_str, True, current_theme["text"])
    score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
    screen.blit(score_surf, score_rect)

    pg.display.update()
    pg.time.wait(2000)

def show_pause_screen() -> None:
    """Отображает экран паузы."""
    pause_font = pg.font.SysFont('arial', 80, bold=True)
    overlay = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))
    text = pause_font.render("PAUSED", True, current_theme["text"])
    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(text, text_rect)
    pg.display.update()

def shake_screen(intensity: int = 10, duration: int = 15) -> None:
    """Создает эффект тряски экрана.

    Args:
        intensity (int, optional): Сила смещения в пикселях. По умолчанию 10.
        duration (int, optional): Количество кадров тряски. По умолчанию 15.
    """
    for _ in range(duration):
        dx = random.randint(-intensity, intensity)
        dy = random.randint(-intensity, intensity)
        snapshot = screen.copy()
        screen.fill((0, 0, 0))
        screen.blit(snapshot, (dx, dy))
        pg.display.update()
        pg.time.wait(20)