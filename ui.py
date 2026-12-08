import pygame as pg
import random
from setup import screen
from constants import (
    BOARD_BACKGROUND_COLOR, SCREEN_WIDTH, SCREEN_HEIGHT,
    GRID_SIZE, TEXT_COLOR
)


def show_start_screen():
    title_font = pg.font.SysFont('arial', 110, bold=True)
    text_font = pg.font.SysFont('arial', 32)
    blink_font = pg.font.SysFont('arial', 48, bold=True)
    
    blink_timer = 0
    show_blink = True
    
    while True:
        screen.fill(BOARD_BACKGROUND_COLOR)
        
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pg.draw.line(screen, (20, 20, 20), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pg.draw.line(screen, (20, 20, 20), (0, y), (SCREEN_WIDTH, y))
            
        pg.draw.rect(screen, (255, 0, 0), (SCREEN_WIDTH // 2 + 40, SCREEN_HEIGHT - 80, GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, (0, 255, 0), (SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT - 80, GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, (0, 200, 0), (SCREEN_WIDTH // 2 - 40, SCREEN_HEIGHT - 80, GRID_SIZE, GRID_SIZE))
        pg.draw.rect(screen, (0, 150, 0), (SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT - 80, GRID_SIZE, GRID_SIZE))

        title_text = "SNAKE GAME"
        
        title_shadow = title_font.render(title_text, True, (0, 100, 0))
        screen.blit(title_shadow, title_shadow.get_rect(center=(SCREEN_WIDTH // 2 + 5, SCREEN_HEIGHT // 4 + 5)))
        
        title = title_font.render(title_text, True, (0, 255, 0))
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)))
        
        inst1 = text_font.render("Use ARROW KEYS to move", True, (200, 200, 200))
        inst2 = text_font.render("Eat apples to grow and speed up", True, (200, 200, 200))
        inst3 = text_font.render("Don't hit yourself or stones!", True, (200, 200, 200))
        
        screen.blit(inst1, inst1.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40)))
        screen.blit(inst2, inst2.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10)))
        screen.blit(inst3, inst3.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60)))
        
        if pg.time.get_ticks() - blink_timer > 500:
            show_blink = not show_blink
            blink_timer = pg.time.get_ticks()
            
        if show_blink:
            start_text = blink_font.render("Press SPACE to start", True, (255, 255, 0))
            screen.blit(start_text, start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150)))
        
        pg.display.update()
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                raise SystemExit
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    return


def show_game_over(score):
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
    score_surf = game_over_font.render(score_str, True, (255, 255, 255))
    score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
    screen.blit(score_surf, score_rect)

    pg.display.update()
    pg.time.wait(2000)


def show_pause_screen():
    pause_font = pg.font.SysFont('arial', 80, bold=True)
    
    overlay = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 150))
    screen.blit(overlay, (0, 0))
    
    text = pause_font.render("PAUSED", True, (255, 255, 255))
    text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
    screen.blit(text, text_rect)
    
    pg.display.update()


def shake_screen(intensity=10, duration=15):
    for _ in range(duration):
        dx = random.randint(-intensity, intensity)
        dy = random.randint(-intensity, intensity)
        
        snapshot = screen.copy()
        screen.fill((0, 0, 0))
        screen.blit(snapshot, (dx, dy))
        
        pg.display.update()
        pg.time.wait(20)