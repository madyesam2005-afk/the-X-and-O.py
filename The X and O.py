from tkinter import *

window = Tk()
window.title("Tic-Tac-Toe ")

players = ["X", "O"]
human = "X"
ai = "O"
player = human

game_btns = [[0 for _ in range(3)] for _ in range(3)]

#game_btns = [
#      [o, x, 0],  
#      [0, 0, 0],  
#      [0, 0, 0]   
#]

def move(board):
    for row in board:
        if "" in row:
            return True
    return False




def checking(board):
    
    for row in range(3):

        if board[row][0] == board[row][1] == board[row][2] != "":
            return 1 if board[row][0] == ai else -1

    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != "":
            return 1 if board[0][col] == ai else -1
    
    if board[0][0] == board[1][1] == board[2][2] != "":
        return 1 if board[0][0] == ai else -1
    

    if board[0][2] == board[1][1] == board[2][0] != "":
        return 1 if board[0][2] == ai else -1
    
    return 0


def minimax(board, depth, max, alpha, beta):
    score = checking(board)

    if score == 1 or score == -1:
        return score
    if not move(board):
        return 0

    if max:
        best = -float('inf')
        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = ai
                    value = minimax(board, depth + 1, False, alpha, beta)
                    board[i][j] = ""
                    best = max(best, value)
                    alpha = max(alpha, best)
                    if beta <= alpha:
                        break
        return best
    else:
        best = float('inf')
        for i in range(3):
            for j in range(3):
                if board[i][j] == "":
                    board[i][j] = human
                    value = minimax(board, depth + 1, True, alpha, beta)
                    board[i][j] = ""

                    best = min(best, value)
                    beta = min(beta, best)
                    if beta <= alpha:
                        break
        return best


def ai_move():
    best_val = -float('inf')
    move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if game_btns[i][j]['text'] == "":
                game_btns[i][j]['text'] = ai
                board = [[game_btns[r][c]['text'] for c in range(3)] for r in range(3)]
                move_val = minimax(board, 0, False, -float('inf'), float('inf'))
                game_btns[i][j]['text'] = ""
                if move_val > best_val:
                    best_val = move_val
                    move = (i, j)

    if move != (-1, -1):
        game_btns[move[0]][move[1]].config(text=ai)
        if check_winner() == False:
            label.config(text=(human + " turn"))
        elif check_winner() == True:
            label.config(text=(ai + " wins!"))
        elif check_winner() == 'tie':
            label.config(text=("Tie, No Winner!"))


def human_move(row, col):
    global player
    if game_btns[row][col]['text'] == "" and check_winner() == False:
        game_btns[row][col].config(text=player)

        if check_winner() == False:
            label.config(text=(ai + " turn"))
            window.update()
            ai_move()
        elif check_winner() == True:
            label.config(text=(player + " wins!"))
        elif check_winner() == 'tie':
            label.config(text=("Tie, No Winner!"))


def check_winner():
    for row in range(3):
        if game_btns[row][0]['text'] == game_btns[row][1]['text'] == game_btns[row][2]['text'] != "":
           
            return True

    for col in range(3):
        if game_btns[0][col]['text'] == game_btns[1][col]['text'] == game_btns[2][col]['text'] != "":
      
            return True

    if game_btns[0][0]['text'] == game_btns[1][1]['text'] == game_btns[2][2]['text'] != "":
       
        return True

    if game_btns[0][2]['text'] == game_btns[1][1]['text'] == game_btns[2][0]['text'] != "":
       
        return True

    if not move([[game_btns[r][c]['text'] for c in range(3)] for r in range(3)]):
    
        return 'tie'

    return False


def start_new_game():
    global player
    player = human
    label.config(text=(player + " turn"))
    for row in range(3):
        for col in range(3):
            game_btns[row][col].config(text="")


label = Label(text=(player + " turn"), font=('consolas', 40))
label.pack(side="top")

restart_btn = Button(text="Restart", font=('consolas', 20), command=start_new_game)
restart_btn.pack(side="top")

btns_frame = Frame(window)
btns_frame.pack()

for row in range(3):
    for col in range(3):
        game_btns[row][col] = Button(btns_frame, text="", font=('consolas', 50), width=4, height=1,
                                     command=lambda row=row, col=col: human_move(row, col))
        game_btns[row][col].grid(row=row, column=col)

window.mainloop()

