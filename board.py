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
        if row >= 0 and row < 9 and col >= 0 and col < 9:
            self.selected = (row, col)

    def click(self, x, y):
        if x >= 0 and x < BOARD_SIZE and y >= 0 and y < BOARD_SIZE:
            row = y // CELL_SIZE
            col = x // CELL_SIZE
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

    def draw(self):
        for i in range(10):
            if i % 3 == 0:
                line_width = THICK_LINE
            else:
                line_width = THIN_LINE

            position = i * CELL_SIZE

            pygame.draw.line(self.screen, LINE_COLOR, (0,position), (BOARD_SIZE, position), line_width)

            pygame.draw.line(self.screen, LINE_COLOR, (position, 0), (position, BOARD_SIZE), line_width)

        if self.selected is not None:
            row = self.selected[0]
            col = self.selected[1]

            x = col * CELL_SIZE
            y = row * CELL_SIZE

            pygame.draw.rect(self.screen, SELECT_COLOR, (x, y, CELL_SIZE, CELL_SIZE), THICK_LINE)


