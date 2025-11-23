import random

size = None
players = ['X', 'O']
first_player = random.choice([0, 1]) 
current_player = first_player


def show_board(board):
    print(' ', *(range(1, len(board)+1)))
    for i, row in enumerate(board):
        print(i+1, *row)


def check_win(board, symbol):
    n = len(board)
    
    for i in range(n):
        if all(board[i][j] == symbol for j in range(n)): return True
        if all(board[j][i] == symbol for j in range(n)): return True
    
    if all(board[i][i] == symbol for i in range(n)): return True
    if all(board[i][n-i-1] == symbol for i in range(n)): return True
    return False


while True:
    
    while True:
        size_input = input("Введите размер поля (от 3 до 9): ")
        if size_input.isdigit() and 3 <= int(size_input) <= 9:
            size = int(size_input)
            break
        else:
            print("Неправильный размер, повторите попытку.")

    
    field = [['.' for _ in range(size)] for _ in range(size)]

    
    while True:
        show_board(field)
        player = players[current_player]
        move = input(f"Ход {player}: укажите строку и столбец (пример: 1 2): ")
        x, y = map(int, move.split()) 
        x -= 1
        y -= 1

        
        if field[x][y] == '.':
            field[x][y] = player
        else:
            print("Эта ячейка уже занята, выберите другую.")
            continue

        
        if check_win(field, player):
            show_board(field)
            print(f"Игрок {player} выиграл!")
            break
        elif all(cell != '.' for row in field for cell in row):
            show_board(field)
            print("Ничья!")
            break

        
        current_player = (current_player + 1) % 2

    
    answer = input("Хочешь сыграть ещё раз? (да/нет): ")
    if answer.lower() != 'да':
        break