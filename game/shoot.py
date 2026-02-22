from game.Consts import BOARD_SIZE, EMPTY, SHIP, HIT, MISS

def parse_shot(text):
    text = text.strip().lower()

    if not text:
        return None

    letter = text[0]
    if letter < 'a' or letter > 'j':
        return None

    number_part = text[1:]
    if not number_part.isdigit():
        return None

    row = int(number_part) - 1

    if row < 0 or row >= BOARD_SIZE:
        return None

    col = ord(letter) - ord('a')

    return (row, col)


def ask_shot():
    while True:
        text = input("\nВведите координаты выстрела (например a5): ")

        if text.lower() in ['exit', 'quit', 'выход']:
            return None

        cords = parse_shot(text)

        if cords is None:
            print(" Неверный формат! Используйте букву A-J и число 1-10")
        else:
            return cords


def apply_shot(board, shot):
    row, col = shot
    cell = board[row][col]

    if cell == EMPTY:
        board[row][col] = MISS
        return "miss"
    elif cell == SHIP:
        board[row][col] = HIT
        return "hit"
    else:
        return "repeat"