"""
Noughts and Crosses (Tic-Tac-Toe) game module.

This module provides all the core functions needed to play a game of
Noughts and Crosses against the computer, save scores, and display a
leaderboard.
"""

import random
import os.path
import json

random.seed()
"""
random.seed()

English:
Sets the starting value for the random number generator, making random results repeatable.

Nepali:
Random number generator को सुरुवाती मान (seed) सेट गर्ने function हो, जसले एउटै random परिणाम फेरि-फेरि प्राप्त गर्न मद्दत गर्छ।
"""


def draw_board(board):
    """Print the current state of the noughts and crosses board.

    Args:
        board (list): A 3x3 list of lists representing the game board.
    """
    print('-------------')
    for row in board:
        print('|', row[0], '|', row[1], '|', row[2], '|')
        print('-------------')


def welcome(board):
    """Print the welcome message and display the initial board.

    Args:
        board (list): A 3x3 list of lists representing the game board.
    """
    print('Welcome to the "Unbeatable Noughts and Crosses" game.')
    print('The board layout is shown below:')
    draw_board(board)
    print('When it is your turn, please type the number corresponding')
    print('to the square you want to mark with your X.')


def initialise_board(board):
    """Set every cell of the board to a single space character.

    Args:
        board (list): A 3x3 list of lists representing the game board.

    Returns:
        list: The board with every cell reset to ' '.
    """
    for row in range(3):
        for col in range(3):
            board[row][col] = ' '
    return board


def get_player_move(board):
    """Ask the human player which cell to place their X in.

    The player is asked to enter a number between 1 and 9. The
    function keeps asking until a valid, unoccupied cell is chosen.

    Args:
        board (list): A 3x3 list of lists representing the game board.

    Returns:
        tuple: The (row, col) of the chosen cell.
    """
    valid_move = False
    row, col = -1, -1
    while not valid_move:
        try:
            choice = int(input('Choose your square: '))
            if choice < 1 or choice > 9:
                print('Please enter a number between 1 and 9.')
                continue
            row = (choice - 1) // 3
            col = (choice - 1) % 3
            if board[row][col] != ' ':
                print('That square is already taken, please choose again.')
            else:
                valid_move = True
        except ValueError:
            print('Please enter a valid number between 1 and 9.')
    return row, col


def choose_computer_move(board):
    """Choose a cell for the computer to place its nought in.

    The computer plays strategically:
    1. If the computer can win in one move, it takes that move.
    2. Otherwise, if the player can win in one move, the computer
       blocks that move.
    3. Otherwise, if the centre square is free, it takes the centre.
    4. Otherwise, if a corner square is free, it takes a corner.
    5. Otherwise, it takes any remaining free square.

    Args:
        board (list): A 3x3 list of lists representing the game board.

    Returns:
        tuple: The (row, col) chosen for the computer's move.
    """
    # 1. Try to find a winning move for the computer.
    for row in range(3):
        for col in range(3):
            if board[row][col] == ' ':
                board[row][col] = 'O'
                if check_for_win(board, 'O'):
                    board[row][col] = ' '
                    return row, col
                board[row][col] = ' '

    # 2. Try to block a winning move for the player.
    for row in range(3):
        for col in range(3):
            if board[row][col] == ' ':
                board[row][col] = 'X'
                if check_for_win(board, 'X'):
                    board[row][col] = ' '
                    return row, col
                board[row][col] = ' '

    # 3. Take the centre if it is free.
    if board[1][1] == ' ':
        return 1, 1

    # 4. Take a free corner if one is available.
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    free_corners = [c for c in corners if board[c[0]][c[1]] == ' ']
    if free_corners:
        return random.choice(free_corners)

    # 5. Take any remaining free square.
    free_cells = [(r, c) for r in range(3) for c in range(3)
                  if board[r][c] == ' ']
    return random.choice(free_cells)


def check_for_win(board, mark):
    """Check whether the given mark has achieved a winning line.

    Args:
        board (list): A 3x3 list of lists representing the game board.
        mark (str): The mark to check for, either 'X' or 'O'.

    Returns:
        bool: True if the mark occupies a winning row, column or
        diagonal, False otherwise.
    """
    # Check rows and columns.
    for i in range(3):
        if board[i][0] == mark and board[i][1] == mark and board[i][2] == mark:
            return True
        if board[0][i] == mark and board[1][i] == mark and board[2][i] == mark:
            return True

    # Check diagonals.
    if board[0][0] == mark and board[1][1] == mark and board[2][2] == mark:
        return True
    if board[0][2] == mark and board[1][1] == mark and board[2][0] == mark:
        return True

    return False


def check_for_draw(board):
    """Check whether all cells on the board are occupied.

    Args:
        board (list): A 3x3 list of lists representing the game board.

    Returns:
        bool: True if there are no empty cells left, False otherwise.
    """
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True


def play_game(board):
    """Play a full game of noughts and crosses.

    The board is initialised and drawn, then the player and computer
    take turns making moves until either a win or a draw occurs.

    Args:
        board (list): A 3x3 list of lists representing the game board.

    Returns:
        int: 1 if the player wins, -1 if the computer wins, 0 if the
        game is a draw.
    """
    initialise_board(board)
    draw_board(board)

    while True:
        # Player's turn.
        row, col = get_player_move(board)
        board[row][col] = 'X'
        draw_board(board)

        if check_for_win(board, 'X'):
            print('Congratulations, you have won the game!')
            return 1
        if check_for_draw(board):
            print('The game has ended in a draw.')
            return 0

        # Computer's turn.
        row, col = choose_computer_move(board)
        board[row][col] = 'O'
        print('Computer chose the following move:')
        draw_board(board)

        if check_for_win(board, 'O'):
            print('Sorry, the computer has won the game.')
            return -1
        if check_for_draw(board):
            print('The game has ended in a draw.')
            return 0


def menu():
    """Display the menu and ask the user to choose an option.

    Returns:
        str: The user's validated choice, one of '1', '2', '3' or 'q'.
    """
    print()
    print('Please choose one of the following options:')
    print('    1 - Play the game')
    print('    2 - Save your score in the leaderboard')
    print('    3 - Load and display the leaderboard')
    print('    q - End the program')
    print()

    choice = input('1, 2, 3, or q? ')
    while choice not in ('1', '2', '3', 'q'):
        choice = input('Invalid choice. Please enter 1, 2, 3, or q: ')
    return choice


def load_scores():
    """Load the leaderboard scores from the leaderboard.txt file.

    Returns:
        dict: A dictionary with player names as keys and their scores
        as values. An empty dictionary is returned if the file does
        not exist.
    """
    leaders = {}
    if os.path.exists('leaderboard.txt'):
        with open('leaderboard.txt', 'r', encoding='utf-8') as file:
            leaders = json.load(file)
    return leaders
"""
json.load()

English:
Reads JSON data from a file and converts it into a Python object.

Nepali:
फाइलबाट JSON data पढेर त्यसलाई Python object मा परिवर्तन गर्ने function हो।
"""


def save_score(score):
    """Ask the player for their name and save their score.

    The existing leaderboard is loaded, the new score is added (or
    updated) under the player's name, and the leaderboard is written
    back to the leaderboard.txt file.

    Args:
        score (int): The player's total score to be saved.
    """
    player_name = input('Please enter your name: ')
    leaders = load_scores()
    leaders[player_name] = score
    with open('leaderboard.txt', 'w', encoding='utf-8') as file:
        json.dump(leaders, file)
        """
json.dump()

English:
Converts a Python object into JSON format and writes it directly to a file.

Nepali:
Python को data लाई JSON format मा परिवर्तन गरेर सिधै फाइलमा save (लेख्ने) गर्ने function हो।
"""


def display_leaderboard(leaders):
    """Display the leaderboard scores.

    Args:
        leaders (dict): A dictionary with player names as keys and
        their scores as values.
    """
    print()
    print('=========== Leaderboard ===========')
    print(f'{"Name":<20}{"Score":>10}')
    for name, score in leaders.items():
        print(f'{name:<20}{score:>10}')
    print('====================================')
