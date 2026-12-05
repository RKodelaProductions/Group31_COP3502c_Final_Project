import pygame
import math
import copy
from constants import *
from sudoku_generator import generate_sudoku
from cell import Cell


N = BOARD_SIZE // CELL_SIZE
BOX_LENGTH = int(math.sqrt(N))


class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None
        self.cells = []
        removed = REMOVED_CELLS[difficulty]
        self.board = generate_sudoku(9, removed)

        self.original_board = copy.deepcopy(self.board)

        for row in range(N):
            cell_row = []

            for col in range(N):
                cell = Cell(self.board[row][col], row, col, self.screen)
                cell_row.append(cell)
            self.cells.append(cell_row)



    def select(self, row, col):
        if row >= 0 and row < N and col >= 0 and col < N:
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

        for row in self.cells:
            for cell in row:
                cell.draw()

        for i in range(N + 1):
            if i % BOX_LENGTH == 0:
                line_width = THICK_LINE
            else:
                line_width = THIN_LINE


            x = i * CELL_SIZE
            y = i * CELL_SIZE


            pygame.draw.line(self.screen, LINE_COLOR, (0,y), (BOARD_SIZE, y), line_width)

            pygame.draw.line(self.screen, LINE_COLOR, (x, 0), (x, BOARD_SIZE), line_width)

        if self.selected is not None:
            row = self.selected[0]
            col = self.selected[1]

            x = col * CELL_SIZE
            y = row * CELL_SIZE

            pygame.draw.rect(self.screen, SELECT_COLOR, (x, y, CELL_SIZE, CELL_SIZE), THICK_LINE)



    def sketch(self, value):
        if self.selected is not None:
            row = self.selected[0]
            col = self.selected[1]

            if self.original_board[row][col] == 0:
                cell = self.get_selected_cell()
                cell.set_sketched_value(value)

    def update_board(self):
        for row in range(N):
            for col in range(N):
                self.board[row][col] = self.cells[row][col].value


    def place_number(self, value):
        if self.selected is not None:
            row = self.selected[0]
            col = self.selected[1]

            if self.original_board[row][col] == 0:
                cell = self.get_selected_cell()
                cell.set_cell_value(value)
                cell.set_sketched_value(0)

                self.update_board()


    def clear(self):
        if self.selected is not None:
            row = self.selected[0]
            col = self.selected[1]

            if self.original_board[row][col] == 0:
                cell = self.get_selected_cell()
                cell.set_cell_value(0)
                cell.set_sketched_value(0)

                self.update_board()

    def reset_to_original(self):

        for row in range(N):
            for col in range(N):
                value = self.original_board[row][col]

                self.cells[row][col].set_cell_value(value)
                self.cells[row][col].set_sketched_value(0)

        self.selected = None
        self.update_board()


    def find_empty(self):
        self.update_board()

        for row in range(N):
            for col in range(N):
                if self.board[row][col] == 0:
                    return (row, col)

        return None

    def is_full(self):
        if self.find_empty() is None:
            return True
        else:
            return False

    def check_board(self):
        self.update_board()

        numbers = list(range(1, N+1))

        for row in range(N):
            if sorted(self.board[row]) != numbers:
                return False

        for col in range(N):
            column = []

            for row in range(N):
                column.append(self.board[row][col])

            if sorted(column) != numbers:
                return False

        for row_start in range(0, N, BOX_LENGTH):
            for col_start in range(0, N, BOX_LENGTH):
                box = []

                for row in range(row_start, row_start + BOX_LENGTH):
                    for col in range(col_start, col_start + BOX_LENGTH):
                        box.append(self.board[row][col])

                if sorted(box) != numbers:
                    return False

        return True

