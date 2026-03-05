# Ultimate Tic Tac Toe Game Logic Documentation

This document outlines the `UltimateTicTacToe` class defined in `game_logic.py`, which implements the game logic for an Ultimate Tic Tac Toe game. This includes managing the game state, processing moves, and determining game outcomes.

## Class Overview

The `UltimateTicTacToe` class manages the state of an Ultimate Tic Tac Toe game, including the current player, the state of the 9x9 game board, the winners of each mini-board, and the logic to determine the overall game winner.

## Initialization

- **`__init__(self)`**: Initializes a new game with an empty 9x9 board, sets the starting player, and resets other game state variables.

## Methods

### `start_game(self, username)`

- Starts a new game with the given username.
- **Parameters**:
  - `username` (str): The username of the player starting the game.

### `restart_game(self)`

- Restarts the current game, maintaining the same player as the starter.

### `check_mini_board_winner(self, mini_board_index)`

- Checks if there is a winner on a specific mini-board.
- **Parameters**:
  - `mini_board_index` (int): The index of the mini-board to check.
- **Returns**:
  - The winner ('X' or 'O') of the specified mini-board, or `None` if there's no winner yet.

### `check_overall_winner(self)`

- Checks if there is an overall winner of the game by examining the winners of the mini-boards.
- **Returns**:
  - The overall winner ('X' or 'O'), or `None` if there's no overall winner yet.

### `make_move(self, board_index, cell_index)`

- Processes a move made by the current player on a specified cell of a specified mini-board.
- **Parameters**:
  - `board_index` (int): The index of the mini-board where the move is made.
  - `cell_index` (int): The index of the cell within the mini-board where the move is made.
- **Returns**:
  - A dictionary with the move's result, including success status, the current player, the state of the boards, the winners of the mini-boards if any, the next eligible mini-board, and the overall game winner if the game ends.

## Game Flow

1. The game is initialized or started with `start_game`.
2. Players make moves in turn by calling `make_move`.
3. The game checks for winners on mini-boards and the overall board after each move.
4. The game can be restarted at any time with `restart_game`.

This class does not handle player authentication or maintain a database of game states; it solely manages the game logic and state in-memory.
