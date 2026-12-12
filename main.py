"""Главный модуль запуска игры «Змейка».

Этот файл является точкой входа в приложение. 
Он импортирует класс Game и запускает игровой цикл.
"""

import pygame as pg
from src.core.game import Game

if __name__ == '__main__':
    """Запускает игру и завершает работу Pygame после выхода."""
    game = Game()
    game.run()
    pg.quit()