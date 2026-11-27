

# ------------------------ IMPORTS ------------------------------ #
import tkinter as tk
from tkinter import messagebox

# ----------------------------- SETUP ----------------------------- #
mainWindow = tk.Tk()
mainWindow.title('Super Tic-Tac-Toe')

# the board and the side panel get their own frames so they never overlap
boardFrame = tk.Frame(mainWindow)
boardFrame.grid(row=0, column=0, padx=10, pady=10)
sideFrame = tk.Frame(mainWindow)
sideFrame.grid(row=0, column=1, padx=10, pady=10, sticky='n')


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
    ''' Callback function for easy button. Selects Easy mode for the game.
    '''
    global hardMode
    hardMode = False
    hard.destroy()
    easy.destroy()
    mode.config(text='Game Mode: Easy')

def hard_pressed():
    ''' Callback function for hard button. Selects Hard mode for the game.
    '''
    global hardMode   
    hardMode = True
    hard.destroy()
    easy.destroy()
    mode.config(text='Game Mode: Hard')

def toggle(c):
    ''' Function to switch colour of buttons while making the grids.
    '''
    if c == 0:
        return 1
    else:
        return 0

def check_win(board,mark):
    ''' Check if a board, global or local, has been won based on rules of Tic-Tac-Toe.
    '''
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
    '''Checks if a board has become filled without any player winning it
    '''
    for row in board:
        if '' in row:
            return False
    return True

def game_drawn(board_index):
    '''Checks the board to see if the game is drawn -> there is no playable board and no one has won.
    '''
    # 2 base cases
    if board_index == len(states):
        return True  # No playable board

    board = states[board_index]
    if type(board) == list and not is_full(board):
        return False  # Playable board exists

    return game_drawn(board_index + 1)

def clicked(i, r, c):
    ''' Callback for each button in the main game board.
    After each button press, checks:
        - if the button click is valid based on game rules;
        - if game is over after that click.
    '''
    global p1, nextBoard, gameOver

    if gameOver:
        return
    if nextBoard is not None and i != nextBoard:
        return
    if type(states[i]) != list:
        return
    if hardMode is None:
        return

    if p1:
        nishan = 'X'
    else:
        nishan = 'O'


    if type(states[i]) == list and states[i][r][c] == '':

        buttons[i][r][c].config(text=nishan)
        states[i][r][c] = nishan

        if i % 2 == 0:
            colour = 0
        else:
            colour = 1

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
                    buttons[i][ro][co] = tk.Label(boardFrame, text=nishan, width=7, height=3, bg=colours[colour], font = ('Calibri', 12))
                    buttons[i][ro][co].grid(row = row + ro, column = col + co, sticky='nsew')

            if check_win(big_board(), nishan):
                messagebox.showinfo('Game over', nishan + ' wins the game!')
                gameOver = True

        #  announce a draw instead of leaving the game stuck
        if not gameOver and game_drawn(0):
            messagebox.showinfo('Game over', 'The game is a draw!')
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
            buttons[i][r][c] = tk.Button(boardFrame, width=7, height=3, bg=colours[colour], command = lambda i=i, r=r, c=c: clicked(i, r, c), font = ('Calibri', 12))
            buttons[i][r][c].grid(row = rowAdder+ r, column = colAdder + c)

mode = tk.Label(sideFrame, text='Select The Game Mode', font=('Calibri', 16), background='light pink')
mode.grid(row=0, column=0, columnspan=2, pady=5)

easy = tk.Button(sideFrame, text='easy', width=7, height=3, bg='light yellow', command = easy_pressed, font = ('Calibri', 12))
hard = tk.Button(sideFrame, text='hard', width=7, height=3, bg='light yellow', command = hard_pressed, font = ('Calibri', 12))
easy.grid(row=1, column=0, pady=5)
hard.grid(row=1, column=1, pady=5)

## Rules Label
rules = tk.Label(sideFrame, text='''RULES

1. X goes first and can play in any empty square.

2. The square you pick decides which small board
your opponent must play on next. Example: if X
plays the bottom right square of a small board,
O must play on the bottom right small board.

3. Get three in a row on a small board to win it.
That board is then filled with your letter and is
no longer in play.

4. If you are sent to a board that is already won
or full, you may play on any available board.

5. Win three small boards in a row to win the game.
If no moves are left, the game is a draw.''',
font=('Calibri', 10), background='light blue', justify='left', padx=10, pady=10)

rules.grid(row=2, column=0, columnspan=2, pady=10)

mainWindow.mainloop()
