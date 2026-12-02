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
buttons = {i : [[None for j in range(3)] for k in range(3)] for i in range(9)} # frontend display
states = {i : [['' for j in range(3)] for k in range(3)] for i in range(9)} # for backend computation
p1 = True # p1 = player1 = X
nextBoard = None
gameOver = False
hardMode = None
timeLeft = 7      # seconds left in the current turn (Hard mode)
timerId = None    # remembers the scheduled countdown so it can be cancelled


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
    timerLabel.grid(row=1, column=0, columnspan=2, pady=5)
    start_timer()

def start_timer():
    ''' Gives the current player a fresh 7 seconds.
    '''
    global timeLeft
    timeLeft = 7
    count_down()

def count_down():
    ''' Runs once every second. Passes the turn to the opponent when time runs out.
    '''
    global timeLeft, timerId, p1

    if p1:
        nishan = 'X'
    else:
        nishan = 'O'

    if timeLeft == 0:
        p1 = not p1 # pass the turn
        if p1:
            opp = 'X'
        else:
            opp = 'O'
        messagebox.showinfo("Time's up", nishan + ' ran out of time. The move is passed to ' + opp + '.')
        start_timer() # starts after the message box is closed
    else:
        timerLabel.config(text=nishan + "'s turn: " + str(timeLeft) + ' seconds')
        timeLeft -= 1
        timerId = mainWindow.after(1000, count_down) # recursive callback

def toggle(c):
    ''' Function to switch colour of buttons while making the grids.
    '''
    if c == 0:
        return 1
    else:
        return 0

def check_win(board, mark):
    ''' Check if a board, global or local, has been won based on rules of Tic-Tac-Toe.
    '''
    for r in range(3): # horizontal check
        if board[r][0] == mark and board[r][1] == mark and board[r][2] == mark:
            return True
    for c in range(3): # vertical check
        if board[0][c]== mark and board[1][c] == mark and board[2][c] == mark:
            return True
    if board[0][0] == mark and board[1][1] == mark and board[2][2] == mark: # diagonal check
        return True
    if board[0][2] == mark and board[1][1] == mark and board[2][0] == mark: # reverse diagonal check
        return True
    return False    

def big_board():
    ''' Reduces big board to one small one to make checks easier
    '''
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

    return game_drawn(board_index + 1) # recursive case

def clicked(i, r, c):
    ''' Callback for each button in the main game board.
    After each button press, checks:
        - if the button click is valid based on game rules;
        - if game is over after that click.
    '''
    global p1, nextBoard, gameOver

    if gameOver: # game won/tied
        return
    if nextBoard != None and i != nextBoard: # invalid small board
        return
    if hardMode == None: # No mode yet chosen
        return

    if p1:
        nishan = 'X'
    else:
        nishan = 'O'


    if type(states[i]) == list and states[i][r][c] == '':

        buttons[i][r][c].config(text=nishan) # changes the button's display text to player's mark
        states[i][r][c] = nishan

        if hardMode:
            mainWindow.after_cancel(timerId) # for stopping the timer after a move was made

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

            # changes buttons into labels
            for ro in range(3):
                for co in range(3):
                    buttons[i][ro][co].destroy() # destroys all buttons
                    buttons[i][ro][co] = tk.Label(boardFrame, text=nishan, width=7, height=3, bg=colours[colour], font = ('Calibri', 12)) # replaces buttons with labels -> labels cannot be clicked
                    buttons[i][ro][co].grid(row = row + ro, column = col + co, sticky='nsew')

            if check_win(big_board(), nishan): # win checking
                messagebox.showinfo('Game over', nishan + ' wins the game!')
                gameOver = True

        #  announce a draw instead of leaving the game stuck
        if not gameOver and game_drawn(0):
            messagebox.showinfo('Game over', 'The game is a draw!')
            gameOver = True

        # decide the small board where the opponent must play
        nextBoard = r * 3 + c
        if type(states[nextBoard]) != list or is_full(states[nextBoard]):
            nextBoard = None

        p1 = not p1 # switch player

        if hardMode and not gameOver:
            start_timer() # timer for every turn

# ----------------------------------- MAIN --------------------------------- #

colAdder = 0
rowAdder = 0
colour = 0
for i in range(9):

    # algo for deciding colour of each button
    if i > 0 and i % 3 == 0:
            rowAdder += 3
            colAdder = 0
            colour = toggle(colour)
    elif i > 0:
        colour = toggle(colour)
        colAdder += 3

    # forming the button grid
    for r in range(3):
        for c in range(3):
            buttons[i][r][c] = tk.Button(boardFrame, width=7, height=3, bg=colours[colour], command = lambda i=i, r=r, c=c: clicked(i, r, c), font = ('Calibri', 12))
            buttons[i][r][c].grid(row = rowAdder+ r, column = colAdder + c)

# Prompting the user to select a mode
mode = tk.Label(sideFrame, text='Select The Game Mode', font=('Calibri', 16), background='light pink')
mode.grid(row=0, column=0, columnspan=2, pady=5)

# buttons for selecting the mode
easy = tk.Button(sideFrame, text='easy', width=7, height=3, bg='light yellow', command = easy_pressed, font = ('Calibri', 12))
hard = tk.Button(sideFrame, text='hard', width=7, height=3, bg='orange', command = hard_pressed, font = ('Calibri', 12))
easy.grid(row=1, column=0, pady=5)
hard.grid(row=1, column=1, pady=5)

## Timer Label (shown only in Hard mode)
timerLabel = tk.Label(sideFrame, font=('Calibri', 14), background='red')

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
If no moves are left, the game is a draw.

6. Hard mode: each turn has a 7 second limit.
If time runs out, the turn passes to the opponent.''',
font=('Calibri', 10), background='light blue', justify='left', padx=10, pady=10)

rules.grid(row=2, column=0, columnspan=2, pady=10)

mainWindow.mainloop() # for keeping the window open unless closed