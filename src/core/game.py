import pygame as pg
from src.config.constants import (
    SPEED, UP, DOWN, LEFT, RIGHT, FONT_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE,
    DIFFICULTY_EASY, DIFFICULTY_NORMAL, DIFFICULTY_HARD
)
from src.utils.setup import screen, clock
from src.core.snake import Snake
from src.core.apple import Apple
from src.core.stone import Stone
from src.utils.ui import show_start_screen, show_game_over, show_pause_screen, shake_screen, current_theme
from src.utils.utils import load_highscore, save_highscore
from src.core.particles import ParticleSystem


class Game:
    def __init__(self):
        self.difficulty = show_start_screen()
        self.settings = self._get_settings()
        self.num_stones = self.settings["stones"]
        self.max_speed = self.settings["max_speed"]
        
        self.snake = Snake()
        self.snake.move()
        self.snake.move()
        
        self.stones = self._create_stones(self.num_stones, self.snake.positions)
        self.apple = Apple(self._get_forbidden_positions(self.snake, self.stones))
        self.particles = ParticleSystem()
        
        self.score = 0
        self.highscore = load_highscore()
        self.font = pg.font.Font(None, FONT_SIZE)
        self.current_speed = SPEED
        self.is_paused = False
        self.is_running = True
        
        try:
            self.eat_sound = pg.mixer.Sound('assets/sounds/eat.wav')
            self.death_sound = pg.mixer.Sound('assets/sounds/death.wav')
        except FileNotFoundError:
            self.eat_sound = None
            self.death_sound = None

    def _get_settings(self):
        if self.difficulty == "easy": return DIFFICULTY_EASY
        elif self.difficulty == "hard": return DIFFICULTY_HARD
        return DIFFICULTY_NORMAL

    def _get_forbidden_positions(self, snake, stones):
        forbidden = list(snake.positions)
        for stone in stones:
            sx, sy = stone.position
            
            stone_cells = [(sx, sy)]
            if stone.is_tall:
                sy_second = (sy + GRID_SIZE) % SCREEN_HEIGHT
                stone_cells.append((sx, sy_second))
            
            for cx, cy in stone_cells:
                forbidden.append((cx, cy))
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx = (cx + dx * GRID_SIZE) % SCREEN_WIDTH
                    ny = (cy + dy * GRID_SIZE) % SCREEN_HEIGHT
                    forbidden.append((nx, ny))
                    
        return forbidden

    def _create_stones(self, num_stones, snake_positions):
        stones = []
        occupied = list(snake_positions)
        
        for _ in range(num_stones):
            while True:
                new_stone = Stone(occupied, is_tall=True)
                sx, sy = new_stone.position
                
                sy_second = (sy + GRID_SIZE) % SCREEN_HEIGHT
                second_part_pos = (sx, sy_second)
                
                if second_part_pos not in occupied:
                    stones.append(new_stone)
                    occupied.extend([new_stone.position, second_part_pos])
                    break
                    
        return stones

    def _restart(self):
        screen.fill(current_theme["bg"])
        self.snake.reset()
        self.snake.move()
        self.snake.move()
        self.particles.particles.clear()
        self.stones = self._create_stones(self.num_stones, self.snake.positions)
        self.apple.randomize_position(self._get_forbidden_positions(self.snake, self.stones))
        
        if self.score > self.highscore:
            self.highscore = self.score
            save_highscore(self.highscore)
            
        self.score = 0
        self.current_speed = SPEED
        self.is_paused = False
        
        if pg.mixer.music.get_busy():
            pg.mixer.music.unpause()

    def run(self):
        screen.fill(current_theme["bg"])
        
        while self.is_running:
            dt = clock.tick(60) / 1000.0
            step_time = 1.0 / self.current_speed
            self.snake.progress += dt / step_time
            
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.is_running = False
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_SPACE:
                        self.is_paused = not self.is_paused
                    if not self.is_paused:
                        self._handle_input(event)

            if self.is_paused:
                show_pause_screen()
                continue
                
            if self.snake.progress >= 1.0:
                self.snake.progress = 0.0
                self.snake.update_direction()
                self.snake.move()
                self._check_collisions()

            self._draw()

    def _handle_input(self, event):
        if event.key == pg.K_UP and self.snake.direction != DOWN:
            self.snake.next_direction = UP
        elif event.key == pg.K_DOWN and self.snake.direction != UP:
            self.snake.next_direction = DOWN
        elif event.key == pg.K_LEFT and self.snake.direction != RIGHT:
            self.snake.next_direction = LEFT
        elif event.key == pg.K_RIGHT and self.snake.direction != LEFT:
            self.snake.next_direction = RIGHT

    def _check_collisions(self):
        head_pos = self.snake.get_head_position()
        
        if head_pos == self.apple.position:
            self.particles.emit(self.apple.position[0], self.apple.position[1], color=(255, 50, 50))
            if self.eat_sound: self.eat_sound.play()
            self.snake.length += 1
            self.snake.pulse_timer = 5
            self.apple.randomize_position(self._get_forbidden_positions(self.snake, self.stones))
            self.score += 1
            self.current_speed = min(self.current_speed + 1, self.max_speed)
            
        else:
            hit_stone = False
            for stone in self.stones:
                sx, sy = stone.position
                if head_pos == (sx, sy):
                    hit_stone = True
                    break
                if stone.is_tall:
                    sy_second = (sy + GRID_SIZE) % SCREEN_HEIGHT
                    if head_pos == (sx, sy_second):
                        hit_stone = True
                        break

            if hit_stone or head_pos in self.snake.positions[1:]:
                if self.death_sound:
                    pg.mixer.music.pause()
                    self.death_sound.play()
                shake_screen()
                show_game_over(self.score)
                self._restart()

    def _draw(self):
        screen.fill(current_theme["bg"])
        
        for stone in self.stones:
            stone.draw()
            
        self.apple.draw()
        self.snake.draw()
        self.particles.update_and_draw(screen)
        
        score_text = self.font.render(f"Score: {self.score}", True, current_theme["text"])
        highscore_text = self.font.render(f"Highscore: {self.highscore}", True, current_theme["text"])
        speed_text = self.font.render(f"Speed: {self.current_speed}", True, (255, 100, 100))
        
        screen.blit(score_text, (10, 10))
        screen.blit(highscore_text, (10, 40))
        screen.blit(speed_text, (10, 70))
        
        pg.display.update()