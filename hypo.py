# ------------------------ IMPORTS ------------------------------ #
import tkinter as tk
from tkinter import messagebox

# ----------------------------- SETUP ----------------------------- #
mainWindow = tk.Tk()
mainWindow.title('Super Tic-Tac-Toe')
mainWindow.geometry('700x700')


# -------------------------- INITIALIZING -------------------------- #
colours = ['pink','light blue']
buttons = {i : [[None for j in range(3)] for k in range(3)] for i in range(9)}
states = {i : [['' for j in range(3)] for k in range(3)] for i in range(9)}
p1 = True
nextBoard = None
gameOver = False
hardMode = None


# -------------------------------- FUNCTIONS ----------------------------------- #

def easy_pressed():
    global hardMode
    hardMode = False
    hard.destroy()
    easy.destroy()
    mode.config(text='Game Mode: Easy')

def hard_pressed():
    global mode
    hardMode = True
    hard.destroy()
    easy.destroy()
    mode.config(text='Game Mode: Hard')

def toggle(c):
    if c == 0:
        return 1
    else:
        return 0

def check_win(board,mark):
    for r in range(3):
        if board[r][0] == mark and board[r][1] == mark and board[r][2] == mark:
            return True
    for c in range(3):
        if board[0][c]== mark and board[1][c] == mark and board[2][c] == mark:
            return True
    if board[0][0] == mark and board[1][1] == mark and board[2][2] == mark:
        return True
    if board[0][2] == mark and board[1][1] == mark and board[2][0] == mark:
        return True
    return False    

def big_board():
    grid = [['' for j in range(3)] for k in range(3)]
    for i in range(9):
        if type(states[i]) == list:
            grid[i // 3][i % 3] = ''
        else:
            grid[i // 3][i % 3] = states[i]
    return grid

def is_full(board):
    for row in board:
        if '' in row:
            return False
    return True

def clicked(i, r, c):
    global p1, nextBoard, gameOver

    # 1. reject invalid clicks
    if gameOver:
        return
    if nextBoard is not None and i != nextBoard:
        return
    if type(states[i]) != list:
        return
    if hardMode == None:
        return

    if p1:
        nishan = 'X'
    else:
        nishan = 'O'


    if type(states[i]) == list and states[i][r][c] == '':
        # 2. place the mark
        buttons[i][r][c].config(text=nishan)
        states[i][r][c] = nishan

        if i % 2 == 0:
            colour = 0
        else:
            colour = 1

        # 3. small board win
        if check_win(states[i], nishan):
            states[i] = nishan

            if i < 3:
                row = 0
            elif i < 6:
                row = 3
            else:
                row = 6
            col = (i % 3) * 3

            for ro in range(3):
                for co in range(3):
                    buttons[i][ro][co].destroy()
                    buttons[i][ro][co] = tk.Label(text=nishan, width=7, height=3, bg=colours[colour], font = ('Calibri', ' 12'))
                    buttons[i][ro][co].grid(row = row + ro, column = col + co)

            if check_win(big_board(), nishan):
                messagebox.showinfo('Game over', nishan + ' wins the game!')
                gameOver = True

        # decide where the opponent must play
        nextBoard = r * 3 + c
        if type(states[nextBoard]) != list or is_full(states[nextBoard]):
            nextBoard = None

        p1 = not p1 # switch player


# ----------------------------------- MAIN --------------------------------- #

colAdder = 0
rowAdder = 0
colour = 0
for i in range(9):

    if i > 0 and i % 3 == 0:
            rowAdder += 3
            colAdder = 0
            colour = toggle(colour)
    elif i > 0:
        colour = toggle(colour)
        colAdder += 3

    for r in range(3):
        
        for c in range(3):
            buttons[i][r][c] = tk.Button(width=7, height=3, bg=colours[colour], command = lambda i=i, r=r, c=c: clicked(i, r, c), font = ('Calibri', ' 12'))
            buttons[i][r][c].grid(row = rowAdder+ r, column = colAdder + c)

## Rules Label
rules = tk.Label(text='''
--------------------- RULES --------------------
------------------------------------------------


1: X goes first and
can play in any of
the empty spots on
the global board!

2: Now it is O’s turn, but O does not get to
pick which of the 9 local boards they will play
on. Whichever square within a local board
your opponent plays on determines the next
local board that you must play on (if X plays
in the bottom right square of their local
board, then O has to play in the local board
at the bottom right of the global board).

3: When you get
three in a row on a
local board, you’ve
won that board and
the board is no
longer in play. Mark
that board with a
large X or O
(whichever letter
won the board).

4: If a local board has
already been won and
you are “sent” there,
you can choose to play
on any local board that
is still available.

5: To win the
game, you need
to win three
local boards in
a row.
''',
    font=('Calibri', '10'), background='light blue')

mode = tk.Label(text='Select The Game Mode', font=('Caibri', '16'), background='light pink')
mode.place(relx=0.65, rely=0.05, anchor='ne')

rules.place(relx = 0.95,
            rely = 0.0,
            anchor = 'ne')

hard = tk.Button(text='hard', width=7, height=3, bg='light yellow', command = hard_pressed, font = ('Calibri', ' 12'))
easy = tk.Button(text='easy', width=7, height=3, bg='light yellow', command = easy_pressed, font = ('Calibri', ' 12'))

hard.place(relx=0.65, rely=0.1, anchor='ne')
easy.place(relx=0.55, rely=0.1, anchor='ne')

mainWindow.mainloop()





