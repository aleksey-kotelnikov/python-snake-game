import pygame as pg

from constants import (
    SPEED, UP, DOWN, LEFT, RIGHT,
    TEXT_COLOR, FONT_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE,
    DIFFICULTY_EASY, DIFFICULTY_NORMAL, DIFFICULTY_HARD,
    THEMES
)
from setup import screen, clock
from snake import Snake
from apple import Apple
from stone import Stone
from ui import show_start_screen, show_game_over, show_pause_screen, shake_screen, current_theme
from utils import load_highscore, save_highscore
from particles import ParticleSystem


def get_forbidden_positions(snake, stones):
    forbidden = list(snake.positions)
    for stone in stones:
        sx, sy = stone.position
        forbidden.append((sx, sy))
        
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx = (sx + dx * GRID_SIZE) % SCREEN_WIDTH
            ny = (sy + dy * GRID_SIZE) % SCREEN_HEIGHT
            forbidden.append((nx, ny))
    return forbidden


def create_stones(num_stones, snake_positions):
    stones = []
    occupied = list(snake_positions)
    
    for _ in range(num_stones):
        while True:
            new_stone = Stone(occupied)
            sx, sy = new_stone.position
            
            sy_second = (sy + GRID_SIZE) % SCREEN_HEIGHT
            second_part_pos = (sx, sy_second)
            
            if second_part_pos not in occupied:
                second_part = Stone([second_part_pos])
                stones.append(new_stone)
                stones.append(second_part)
                occupied.extend([new_stone.position, second_part_pos])
                break
                
    return stones


def main():
    difficulty = show_start_screen()
    
    if difficulty == "easy":
        settings = DIFFICULTY_EASY
    elif difficulty == "hard":
        settings = DIFFICULTY_HARD
    else:
        settings = DIFFICULTY_NORMAL
        
    num_stones = settings["stones"]
    max_speed = settings["max_speed"]
    
    snake = Snake()
    snake.move()
    snake.move()
    
    stones = create_stones(num_stones, snake.positions)
    apple = Apple(get_forbidden_positions(snake, stones))
    particles = ParticleSystem()
    
    score = 0
    highscore = load_highscore()
    font = pg.font.Font(None, FONT_SIZE)
    current_speed = SPEED
    
    is_paused = False
    
    try:
        eat_sound = pg.mixer.Sound('sounds/eat.wav')
        death_sound = pg.mixer.Sound('sounds/death.wav')
    except FileNotFoundError:
        eat_sound = None
        death_sound = None
    
    screen.fill(current_theme["bg"])

    while True:
        dt = clock.tick(60) / 1000.0
        step_time = 1.0 / current_speed
        snake.progress += dt / step_time
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                raise SystemExit
                
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    is_paused = not is_paused
                
                if not is_paused:
                    if event.key == pg.K_UP and snake.direction != DOWN:
                        snake.next_direction = UP
                    elif event.key == pg.K_DOWN and snake.direction != UP:
                        snake.next_direction = DOWN
                    elif event.key == pg.K_LEFT and snake.direction != RIGHT:
                        snake.next_direction = LEFT
                    elif event.key == pg.K_RIGHT and snake.direction != LEFT:
                        snake.next_direction = RIGHT

        if is_paused:
            show_pause_screen()
            continue
            
        if snake.progress >= 1.0:
            snake.progress = 0.0
            snake.update_direction()
            snake.move()

            head_pos = snake.get_head_position()

            if head_pos == apple.position:
                particles.emit(apple.position[0], apple.position[1], color=(255, 50, 50))
                
                if eat_sound:
                    eat_sound.play()
                
                snake.length += 1
                snake.pulse_timer = 5
                
                apple.randomize_position(get_forbidden_positions(snake, stones))
                score += 1
                current_speed = min(current_speed + 1, max_speed)

            elif head_pos in [stone.position for stone in stones] or head_pos in snake.positions[1:]:
                if death_sound:
                    pg.mixer.music.pause()
                    death_sound.play()
                
                shake_screen()
                show_game_over(score)
                
                screen.fill(current_theme["bg"])
                snake.reset()
                snake.move()
                snake.move()
                particles.particles.clear()
                
                stones = create_stones(num_stones, snake.positions)
                apple.randomize_position(get_forbidden_positions(snake, stones))
                
                if score > highscore:
                    highscore = score
                    save_highscore(highscore)
                score = 0
                current_speed = SPEED
                is_paused = False
                
                if pg.mixer.music.get_busy():
                    pg.mixer.music.unpause()

        screen.fill(current_theme["bg"])

        for stone in stones:
            stone.draw()

        apple.draw()
        snake.draw()
        particles.update_and_draw(screen)

        score_text = font.render(f"Score: {score}", True, current_theme["text"])
        highscore_text = font.render(f"Highscore: {highscore}", True, current_theme["text"])
        speed_text = font.render(f"Speed: {current_speed}", True, (255, 100, 100))
        
        screen.blit(score_text, (10, 10))
        screen.blit(highscore_text, (10, 40))
        screen.blit(speed_text, (10, 70))

        pg.display.update()


if __name__ == '__main__':
    main()