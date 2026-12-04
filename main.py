import pygame as pg

from constants import (
    SPEED, BOARD_BACKGROUND_COLOR, UP, DOWN, LEFT, RIGHT,
    TEXT_COLOR, FONT_SIZE, HIGHSSCORE_FILE
)
from setup import screen, clock
from snake import Snake
from apple import Apple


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
    snake = Snake()
    apple = Apple(snake.positions)
    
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

        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position(snake.positions)
            score += 1
            current_speed = min(current_speed + 1, 40)
        elif snake.get_head_position() in snake.positions[1:]:
            snake.reset()
            
            if score > highscore:
                highscore = score
                save_highscore(highscore)
            score = 0
            current_speed = SPEED

        apple.draw()
        snake.draw()

        score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
        highscore_text = font.render(f"Highscore: {highscore}", True, TEXT_COLOR)
        screen.blit(score_text, (10, 10))
        screen.blit(highscore_text, (10, 40))

        pg.display.update()

if __name__ == '__main__':
    main()