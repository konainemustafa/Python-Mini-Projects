
i = False
board = [" "]*9

wins = [
    [0,1,2],
    [3,4,5],
    [6,7,8],
    [0,3,6],
    [1,4,7],
    [2,5,8],
    [0,4,8],
    [2,4,6]
]

def print_board():
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("---------")
    print(board[6] + " | " + board[7] + " | " + board[8])

def check_win_player(player):
    for combo in wins:
        if board[combo[0]] ==  board[combo[1]] == board[combo[2]] == player:
            return True
    return False


print("player 1 is x: " \
        "Player 2 is O: ")

while True:
    print_board()

    player1 = int(input("Player 1 select the box where you want to place X: "))-1
    if board[player1] == " ":
        board[player1] = "X"
    else:
        print("Box already taken , choose another one.")
        continue
    if check_win_player("X"):
        print_board()
        print("PLAYER 1 WINS")
        break
    if " " not in board:
        print("It's a Draw")
        break 
    print_board()

    player2 = int(input("Player 2 select the box where you want to place O: "))-1
    if board[player2] == " ":
        board[player2] = "O"
    else:
        print("Box already taken , choose another one.")
        continue
    if check_win_player("O"):
        print_board()
        print("PLAYER 2 WINS")
        break
    if " " not in board:
        print("It's a Draw")
        break 


