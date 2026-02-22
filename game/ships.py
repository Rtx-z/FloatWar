import random
from game.Consts import BOARD_SIZE, EMPTY, SHIP, FLEET

def _ship_cells(start, length, horizontal):
    row, col = start
    cells = []

    if horizontal:
        for i in range(length):
            cells.append((row, col + i))
    else:
        for i in range(length):
            cells.append((row + i, col))

    return cells


def _can_place(board, cells):
    for row, col in cells:
        if row < 0 or row >= BOARD_SIZE or col < 0 or col >= BOARD_SIZE:
            return False

        if board[row][col] != EMPTY:
            return False

        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nr = row + dr
                nc = col + dc

                if nr < 0 or nr >= BOARD_SIZE or nc < 0 or nc >= BOARD_SIZE:
                    continue

                if board[nr][nc] != EMPTY:
                    if (nr, nc) not in cells:
                        return False

    return True

def random_place(board):
    max_attempts = 300

    while True:
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                board[i][j] = EMPTY

        success = True

        for ship_length in FLEET:
            placed = False

            for _ in range(max_attempts):
                horizontal = random.choice([True, False])
                start_row = random.randint(0, BOARD_SIZE - 1)
                start_col = random.randint(0, BOARD_SIZE - 1)

                cells = _ship_cells((start_row, start_col), ship_length, horizontal)

                if _can_place(board, cells):
                    for row, col in cells:
                        board[row][col] = SHIP
                    placed = True
                    break

            if not placed:
                success = False
                break

        if success:
            break