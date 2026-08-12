import tkinter as tk
from tkinter import messagebox

# Game board
board = ["" for _ in range(9)]

# Check winner
def check_winner(b):
    win_combinations = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b1, c in win_combinations:
        if b[a] == b[b1] == b[c] and b[a] != "":
            return b[a]

    if "" not in b:
        return "Draw"

    return None

# Minimax algorithm
def minimax(b, is_maximizing):
    result = check_winner(b)

    if result == "O":
        return 1
    elif result == "X":
        return -1
    elif result == "Draw":
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if b[i] == "":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = ""
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if b[i] == "":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = ""
                best_score = min(score, best_score)
        return best_score

# AI best move
def ai_move():
    best_score = -float("inf")
    move = -1

    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = "O"
        buttons[move].config(text="O", state="disabled")

    check_game()

# Human move
def human_move(index):
    if board[index] == "":
        board[index] = "X"
        buttons[index].config(text="X", state="disabled")

        if not check_game():
            ai_move()

# Check game state
def check_game():
    result = check_winner(board)

    if result == "X":
        messagebox.showinfo("Game Over", "You win!")
        reset_game()
        return True

    elif result == "O":
        messagebox.showinfo("Game Over", "AI wins!")
        reset_game()
        return True

    elif result == "Draw":
        messagebox.showinfo("Game Over", "It's a draw!")
        reset_game()
        return True

    return False

# Reset game
def reset_game():
    global board
    board = ["" for _ in range(9)]

    for btn in buttons:
        btn.config(text="", state="normal")

# GUI setup
root = tk.Tk()
root.title("Tic-Tac-Toe AI")
root.geometry("320x350")

buttons = []

for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 24),
        width=5,
        height=2,
        command=lambda i=i: human_move(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

reset_btn = tk.Button(root, text="Reset", font=("Arial", 14), command=reset_game)
reset_btn.grid(row=3, column=0, columnspan=3, sticky="nsew")

root.mainloop()