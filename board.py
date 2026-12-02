import pygame
from constants import *


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None
        self.cells = []

    def select(self, row, col):
        if row >= 0 and row < 9 and col >- 0 and col < 9:
            self.selected = (row, col)

    def click(self, x, y):
        if x >- 0 and x < board_size and y >= 0 and y < board_size:
            row = y // cell_size
            row = x // cell_size
            return (row, col)
        else:
            return None

    def get_selected_cell(self):
        if self.selected is None:
            return None

        if self.cells == []:
            return None

        row = self.selected[0]
        col = self.selected[1]

        return self.cells[row][col]


