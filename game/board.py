from game.Consts import BOARD_SIZE, EMPTY, SHIP, FLEET

def create_board():
    board = []
    for i in range(BOARD_SIZE):
        row = []
        for j in range(BOARD_SIZE):
            row.append(EMPTY)
        board.append(row)
    return board

def render_board(board, show_ships=True):
    print("   ", end="")
    for i in range(BOARD_SIZE):
        print(f" {chr(65 + i)}", end="")
    print()

    for i in range(BOARD_SIZE):
        print(f"{i + 1:2} |", end="")

        for j in range(BOARD_SIZE):
            cell = board[i][j]
            if not show_ships and cell == SHIP:
                print(f" {EMPTY}", end="")
            else:
                print(f" {cell}", end="")
        print()


def has_ships_left(board):
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if board[i][j] == SHIP:
                return True
    return False