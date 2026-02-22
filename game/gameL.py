import os
from game.Consts import BOARD_SIZE, EMPTY, SHIP, FLEET
from game.board import create_board, render_board, has_ships_left
from game.ships import random_place
from game.shoot import ask_shot, apply_shot

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def header(current_player):
    print("=" * 30)
    print(f"      ХОД ИГРОКА {current_player}")
    print("=" * 30)


def switch_player(current):
    if current == 1:
        return 2
    else:
        return 1


def select_boards(board1, board2, current):
    if current == 1:
        return board1, board2
    else:
        return board2, board1


def render_turn(my_board, enemy_board):
    print("\nВаше поле:")
    render_board(my_board, show_ships=True)

    print("\nПоле противника:")
    render_board(enemy_board, show_ships=False)


def check_win(enemy_board, player):
    if not has_ships_left(enemy_board):
        clear_screen()
        print("=" * 30)
        print(f"      ИГРОК {player} ПОБЕДИЛ!")
        print("=" * 30)
        return True
    return False


def pause(message="Нажмите Enter, чтобы передать ход следующему игроку..."):
    input(message)


def play_game():
    board1 = create_board()
    board2 = create_board()

    random_place(board1)
    random_place(board2)

    current_player = 1

    while True:
        my_board, enemy_board = select_boards(board1, board2, current_player)

        clear_screen()
        header(current_player)
        render_turn(my_board, enemy_board)

        shot = ask_shot()
        if shot is None:
            break

        result = apply_shot(enemy_board, shot)

        if result == "repeat":
            print("\n Вы уже стреляли в эту клетку")
        elif result == "miss":
            print("\n Промах")
        elif result == "hit":
            print("\n Попадание!")

        if check_win(enemy_board, current_player):
            pause("Нажмите Enter, чтобы выйти...")
            break

        if result != "repeat":
            current_player = switch_player(current_player)
            pause()
        else:
            pause("Нажмите Enter, чтобы продолжить...")