import pygame as pg

from constants import (
    SPEED, BOARD_BACKGROUND_COLOR, UP, DOWN, LEFT, RIGHT,
    TEXT_COLOR, FONT_SIZE, HIGHSSCORE_FILE,
    SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE
)
from setup import screen, clock
from snake import Snake
from apple import Apple
from stone import Stone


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

def show_start_screen():
    """Отображает анимированное меню и ждет нажатия Пробела."""
    title_font = pg.font.SysFont('arial', 80, bold=True)
    text_font = pg.font.SysFont('arial', 24)
    blink_font = pg.font.SysFont('arial', 36, bold=True)
    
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
        screen.blit(title_shadow, title_shadow.get_rect(center=(SCREEN_WIDTH // 2 + 4, SCREEN_HEIGHT // 4 + 4)))
        
        title = title_font.render(title_text, True, (0, 255, 0))
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)))
        
        inst1 = text_font.render("Use ARROW KEYS to move", True, (200, 200, 200))
        inst2 = text_font.render("Eat apples to grow and speed up", True, (200, 200, 200))
        inst3 = text_font.render("Don't hit yourself!", True, (200, 200, 200))
        
        screen.blit(inst1, inst1.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30)))
        screen.blit(inst2, inst2.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10)))
        screen.blit(inst3, inst3.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)))
        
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

def handle_keys(game_object):
    """Обрабатывает нажатия клавиш для управления змейкой."""
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            raise SystemExit
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pg.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pg.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pg.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT


def main():
    """Основная функция игры, запускающая игровой цикл."""
    show_start_screen()
    
    snake = Snake()
    stones = [Stone(snake.positions) for _ in range(5)]
    apple = Apple(snake.positions + [stone.position for stone in stones])
    
    score = 0
    highscore = load_highscore()
    font = pg.font.Font(None, FONT_SIZE)
    current_speed = SPEED
    
    screen.fill(BOARD_BACKGROUND_COLOR)

    while True:
        clock.tick(current_speed)
        screen.fill(BOARD_BACKGROUND_COLOR)
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        head_pos = snake.get_head_position()

        if head_pos == apple.position:
            snake.length += 1
            occupied_positions = snake.positions + [stone.position for stone in stones]
            apple.randomize_position(occupied_positions)
            score += 1
            current_speed = min(current_speed + 1, 40)

        elif head_pos in [stone.position for stone in stones] or head_pos in snake.positions[1:]:
            overlay = pg.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pg.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))

            game_over_font = pg.font.Font(None, 72)
            
            text_str = "💀 GAME OVER 💀"
            
            shadow_surf = game_over_font.render(text_str, True, (0, 0, 0))
            shadow_rect = shadow_surf.get_rect(center=(SCREEN_WIDTH // 2 + 4, SCREEN_HEIGHT // 2 - 30 + 4))
            screen.blit(shadow_surf, shadow_rect)
            
            text_surf = game_over_font.render(text_str, True, (255, 50, 50))
            text_rect = text_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
            screen.blit(text_surf, text_rect)

            score_str = f"Your Score: {score}"
            score_surf = game_over_font.render(score_str, True, (255, 255, 255))
            score_rect = score_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
            screen.blit(score_surf, score_rect)

            pg.display.update()
            pg.time.wait(2000)
            
            screen.fill(BOARD_BACKGROUND_COLOR)
            
            snake.reset()
            
            stones = [Stone(snake.positions) for _ in range(5)]
            apple.randomize_position(snake.positions + [stone.position for stone in stones])
            
            if score > highscore:
                highscore = score
                save_highscore(highscore)
            score = 0
            current_speed = SPEED

        for stone in stones:
            stone.draw()

        apple.draw()
        snake.draw()

        score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
        highscore_text = font.render(f"Highscore: {highscore}", True, TEXT_COLOR)
        screen.blit(score_text, (10, 10))
        screen.blit(highscore_text, (10, 40))

        pg.display.update()

if __name__ == '__main__':
    main()