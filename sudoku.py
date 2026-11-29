import sys
import pygame
from constants import *
from fake_board import Board   # change to: from board import Board  at the merge

N = BOARD_SIZE // CELL_SIZE
MOVES = {pygame.K_UP: (-1, 0), pygame.K_DOWN: (1, 0), pygame.K_LEFT: (0, -1), pygame.K_RIGHT: (0, 1)}


def quit_game():
    pygame.quit()
    sys.exit()


def button(screen, label, center):
    rect = pygame.Rect(0, 0, WIDTH // 5, BUTTON_AREA // 2)
    rect.center = center
    pygame.draw.rect(screen, BUTTON_COLOR, rect)
    text = pygame.font.Font(None, BUTTON_FONT_SIZE).render(label, True, BUTTON_TEXT_COLOR)
    screen.blit(text, text.get_rect(center=center))
    return rect


def button_row(screen, labels, y):
    return {l: button(screen, l, (WIDTH * (i + 1) // (len(labels) + 1), y)) for i, l in enumerate(labels)}


def menu(screen, title, labels):
    """Title + row of buttons. Returns the label that was clicked."""
    while True:
        screen.fill(BG_COLOR)
        text = pygame.font.Font(None, TITLE_FONT_SIZE).render(title, True, LINE_COLOR)
        screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 3)))
        rects = button_row(screen, labels, HEIGHT * 2 // 3)
        pygame.display.update()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                quit_game()
            if e.type == pygame.MOUSEBUTTONDOWN:
                for label, rect in rects.items():
                    if rect.collidepoint(e.pos):
                        return label


def play(screen, difficulty):
    """Runs one game. Returns True (won), False (lost) or None (Restart)."""
    board = Board(WIDTH, HEIGHT, screen, difficulty)
    while True:
        screen.fill(BG_COLOR)
        board.draw()
        rects = button_row(screen, ["Reset", "Restart", "Exit"], BOARD_SIZE + BUTTON_AREA // 2)
        pygame.display.update()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                quit_game()
            elif e.type == pygame.MOUSEBUTTONDOWN:
                pos = board.click(*e.pos)
                if pos is not None:
                    board.select(*pos)
                elif rects["Reset"].collidepoint(e.pos):
                    board.reset_to_original()
                elif rects["Restart"].collidepoint(e.pos):
                    return None
                elif rects["Exit"].collidepoint(e.pos):
                    quit_game()
            elif e.type == pygame.KEYDOWN:
                if e.key in MOVES:
                    if board.selected is None:
                        board.select(0, 0)
                    else:
                        (r, c), (dr, dc) = board.selected, MOVES[e.key]
                        board.select(min(N - 1, max(0, r + dr)), min(N - 1, max(0, c + dc)))
                elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    cell = board.get_selected_cell()
                    if cell and cell.sketched_value:
                        board.place_number(cell.sketched_value)
                        if board.is_full():
                            return board.check_board()
                elif e.key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                    board.clear()
                elif e.unicode in "123456789" and e.unicode:
                    board.sketch(int(e.unicode))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Sudoku")
    while True:
        difficulty = menu(screen, "Welcome to Sudoku", ["Easy", "Medium", "Hard"]).lower()
        won = play(screen, difficulty)
        if won is None:
            continue                                   # Restart -> start screen
        if menu(screen, "Game Won!" if won else "Game Over :(", ["Exit"] if won else ["Restart"]) == "Exit":
            quit_game()


if __name__ == "__main__":
    main()