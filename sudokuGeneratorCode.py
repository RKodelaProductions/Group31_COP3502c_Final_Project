"""
This was adapted from a GeeksforGeeks article "Program for Sudoku Generator"
by Aarti_Rathi and Ankur Trisal
https://www.geeksforgeeks.org/program-sudoku-generator/
"""

import math, random


class SudokuGenerator:
    """
    Generates a Sudoku board: first a full valid solution, then a puzzle made
    by removing a set number of cells from that solution.
    """

    def __init__(self, row_length, removed_cells):
        """
        Creates an empty board and sets up the class variables.

        Parameters:
        row_length is the number of rows/columns of the board (always 9 here)
        removed_cells is the number of cells to clear when making the puzzle

        Return: None
        """
        # Validate the inputs so a bad value fails here with a clear message
        # instead of building a broken board.
        if int(math.sqrt(row_length)) ** 2 != row_length:
            raise ValueError("row_length must be a perfect square (e.g. 9)")
        if not 0 <= removed_cells <= row_length ** 2:
            raise ValueError("removed_cells must be between 0 and row_length squared")

        self.row_length = row_length          # board is row_length x row_length
        self.removed_cells = removed_cells    # how many cells remove_cells() clears
        # 2D list of ints; 0 means "empty cell"
        self.board = [[0 for _ in range(row_length)] for _ in range(row_length)]
        # Side length of one box (3 for a 9x9 board)
        self.box_length = int(math.sqrt(row_length))

    def get_board(self):
        """
        Returns the board as a 2D Python list of numbers.

        Parameters: None
        Return: list[list]
        """
        return self.board

    def print_board(self):
        """
        Prints the board to the console, with dividers between the 3x3 boxes.
        Empty cells show as '.'. Mainly useful for debugging.

        Parameters: None
        Return: None
        """
        for row_index, row in enumerate(self.board):
            # Print a horizontal divider between each band of 3x3 boxes
            if row_index % self.box_length == 0 and row_index != 0:
                print("------+-------+------")
            line = ""
            for col_index, value in enumerate(row):
                # Print a vertical divider between each group of 3 columns
                if col_index % self.box_length == 0 and col_index != 0:
                    line += "| "
                line += (str(value) if value != 0 else ".") + " "
            print(line.rstrip())

    def valid_in_row(self, row, num):
        """
        Checks whether num is unused in the given row.

        Parameters:
        row is the index of the row being checked
        num is the value to look for

        Return: True if num is NOT in the row, False if it is
        """
        return num not in self.board[row]

    def valid_in_col(self, col, num):
        """
        Checks whether num is unused in the given column.

        Parameters:
        col is the index of the column being checked
        num is the value to look for

        Return: True if num is NOT in the column, False if it is
        """
        # Walk down the column, one row at a time
        for row in range(self.row_length):
            if self.board[row][col] == num:
                return False
        return True

    def valid_in_box(self, row_start, col_start, num):
        """
        Checks whether num is unused in a 3x3 box.

        Parameters:
        row_start, col_start are the top-left indices of the box
        num is the value to look for

        Return: True if num is NOT in the box, False if it is
        """
        # Check every cell in the box_length x box_length square
        for row in range(row_start, row_start + self.box_length):
            for col in range(col_start, col_start + self.box_length):
                if self.board[row][col] == num:
                    return False
        return True

    def is_valid(self, row, col, num):
        """
        Checks whether num can legally go at (row, col): it must not already
        appear in that row, that column, or that cell's 3x3 box.

        Parameters:
        row, col are the indices of the cell
        num is the value to test

        Return: boolean
        """
        # Top-left corner of the box containing (row, col).
        # e.g. row 7 -> 7 - (7 % 3) = 6, so the box starts at row 6.
        box_row_start = row - row % self.box_length
        box_col_start = col - col % self.box_length
        return (self.valid_in_row(row, num)
                and self.valid_in_col(col, num)
                and self.valid_in_box(box_row_start, box_col_start, num))

    def fill_box(self, row_start, col_start):
        """
        Fills one 3x3 box with the digits 1-9 in random order, using each
        digit once.

        Parameters:
        row_start, col_start are the top-left indices of the box

        Return: None
        """
        # Shuffle the digits 1-9 once, then deal them out one per cell.
        # This guarantees no repeats without retrying random guesses.
        digits = list(range(1, self.row_length + 1))
        random.shuffle(digits)
        for row in range(row_start, row_start + self.box_length):
            for col in range(col_start, col_start + self.box_length):
                self.board[row][col] = digits.pop()

    def fill_diagonal(self):
        """
        Fills the three boxes on the main diagonal: the ones starting at
        (0,0), (3,3) and (6,6).

        These boxes share no rows or columns, so each one can be filled
        randomly without any conflicts. That gives fill_remaining() a valid
        starting point.

        Parameters: None
        Return: None
        """
        for start in range(0, self.row_length, self.box_length):
            self.fill_box(start, start)

    def fill_remaining(self, row, col):
        """
        DO NOT CHANGE
        Provided for students.
        Fills the remaining cells using recursive backtracking. Should be
        called after the diagonal boxes have been filled.

        Parameters:
        row, col are the coordinates of the first empty (0) cell

        Return: boolean (whether or not the board could be solved)
        """
        if (col >= self.row_length and row < self.row_length - 1):
            row += 1
            col = 0
        if row >= self.row_length and col >= self.row_length:
            return True
        if row < self.box_length:
            if col < self.box_length:
                col = self.box_length
        elif row < self.row_length - self.box_length:
            if col == int(row // self.box_length * self.box_length):
                col += self.box_length
        else:
            if col == self.row_length - self.box_length:
                row += 1
                col = 0
                if row >= self.row_length:
                    return True

        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                if self.fill_remaining(row, col + 1):
                    return True
                self.board[row][col] = 0
        return False

    def fill_values(self):
        """
        DO NOT CHANGE
        Provided for students.
        Builds a complete solution by calling fill_diagonal and fill_remaining.

        Parameters: None
        Return: None
        """
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)

    def remove_cells(self):
        """
        Turns the full solution into a puzzle by setting removed_cells cells
        to 0. Call this after fill_values().

        A cell that is already 0 is never counted again, so exactly
        removed_cells distinct cells end up empty.

        Parameters: None
        Return: None
        """
        # List every cell, then pick removed_cells DIFFERENT ones at random.
        # random.sample never repeats a cell, so no cell is removed twice and
        # there is no loop that could run forever.
        cells = [(r, c) for r in range(self.row_length) for c in range(self.row_length)]
        for row, col in random.sample(cells, self.removed_cells):
            self.board[row][col] = 0


def generate_sudoku(size, removed):
    """
    DO NOT CHANGE
    Provided for students.
    Given a board size and a number of cells to remove, this function:
    1. creates a SudokuGenerator
    2. fills its values to build a full solution
    3. removes the appropriate number of cells
    4. returns the resulting puzzle as a 2D Python list

    Parameters:
    size is the number of rows/columns of the board (9 for this project)
    removed is the number of cells to clear (set to 0)

    Return: list[list] (a 2D Python list representing the board)
    """
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    board = sudoku.get_board()
    sudoku.remove_cells()
    board = sudoku.get_board()
    return board