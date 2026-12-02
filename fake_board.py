# TEMPORARY stand-in for board.py. Delete at the merge.
import pygame
from constants import *

FAKE_WIN = True   # flip to False to see the lose screen
N = BOARD_SIZE // CELL_SIZE


class FakeCell:
    def __init__(self):
        self.value = self.sketched_value = 0


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.screen, self.selected, self.full = screen, None, False
        self.cells = [[FakeCell() for _ in range(N)] for _ in range(N)]

    def draw(self):
        for i in range(N + 1):
            w = THICK_LINE if i % 3 == 0 else THIN_LINE
            pygame.draw.line(self.screen, LINE_COLOR, (0, i * CELL_SIZE), (BOARD_SIZE, i * CELL_SIZE), w)
            pygame.draw.line(self.screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, BOARD_SIZE), w)
        if self.selected:
            r, c = self.selected
            pygame.draw.rect(self.screen, SELECT_COLOR, (c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE), THICK_LINE)

    def select(self, row, col): self.selected = (row, col)
    def get_selected_cell(self): return self.cells[self.selected[0]][self.selected[1]] if self.selected else None

    def click(self, x, y):
        return (y // CELL_SIZE, x // CELL_SIZE) if 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE else None

    def clear(self): pass

    def sketch(self, value):
        if self.selected: self.get_selected_cell().sketched_value = value

    def place_number(self, value): self.full = True   # pretend the board fills up
    def reset_to_original(self): self.full = False
    def is_full(self): return self.full
    def update_board(self): pass
    def find_empty(self): return None
    def check_board(self): return FAKE_WIN