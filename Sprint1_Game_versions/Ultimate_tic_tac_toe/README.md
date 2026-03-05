# Ultimate Tic Tac Toe Game

This repository contains the complete implementation of an Ultimate Tic Tac Toe game, which includes a web server built with the Bottle framework in Python, a SQLite database for user management, and front-end components using HTML, CSS, and JavaScript.

## Components Overview

### Backend (Python)

- **serverAPI.py**: Main server file using the Bottle framework. It defines routes for serving the game's web pages, handling user authentication (login and registration), game actions (e.g., making a move), and static files.
- **game_logic.py**: Contains the `UltimateTicTacToe` class, which encapsulates the game's logic, including board management, move validation, and checking for win conditions.
- **user_info.py**: Defines the `User` class for managing user data, including authentication and updating game statistics.
- **database.py**: Provides functions for database operations such as connecting to the SQLite database, registering users, verifying credentials, and updating user statistics.

### Frontend

- **login.tpl**, **register.tpl**, **game_board.tpl**: HTML templates for the login page, registration page, and the game board, respectively. These are rendered by the server.
- **style.css**: CSS file for styling the web pages.
- **game.js**: JavaScript file that handles the front-end logic of the game, including rendering the game state and sending move actions to the server.

### Database

- **user_info.db**: SQLite database that stores user information, including usernames, passwords, and game statistics.

## Game Flow

1. **User Registration and Login**:
    - New users can register by providing a username and password.
    - Existing users can log in with their credentials.
    - User authentication data is stored and managed in the SQLite database.

2. **Game Board Navigation**:
    - After login, users are directed to the game board page where they can start playing Ultimate Tic Tac Toe.
    - The game board's state is managed by the `UltimateTicTacToe` class in the backend, and moves are processed through AJAX requests to the server.

3. **Playing the Game**:
    - Players take turns making moves on the 9x9 Ultimate Tic Tac Toe board.
    - The game logic validates moves, updates the board state, and checks for win conditions.
    - The frontend dynamically updates the game board based on responses from the server.

4. **Game Completion**:
    - The game concludes when one player wins or the board is fully occupied without a winner.
    - Players can then restart the game or log out.

5. **User Statistics**:
    - The system updates user statistics in the database after each game, including the number of games played, won, and lost.

## Setup and Running the Server

- Ensure Python and the required packages (`bottle`, `sqlite3`) are installed.
- Start the server by running `python serverAPI.py`.
- Access the game through a web browser at `http://localhost:8080`.

## Diagram Overview

![Ultimate tic toe flow](img/Ultimate_tic_tac_toe.png)
