# Ultimate Tic-Tac-Toe Game JavaScript Functionality

This document outlines the JavaScript functionality integrated into the Ultimate Tic-Tac-Toe game, including user registration, login, game moves, and session management.

## Contents
- [Registration Form Submission](#registration-form-submission)
- [Login Form Submission](#login-form-submission)
- [Gameplay Mechanics](#gameplay-mechanics)
  - [Switch Player](#switch-player)
  - [Cell Click Handling](#cell-click-handling)
  - [Board Update](#board-update)
- [Game Restart](#game-restart)
- [Reset Board UI](#reset-board-ui)

## Registration Form Submission
Upon document load, an event listener is attached to the registration form. When the form is submitted, a POST request is sent to the `/register` endpoint with the form data. The response is used to alert the user of the success or failure of their registration attempt.

### Key Functions
- `submitRegistrationForm()`: Submits the registration form data to the server and handles the response.

## Login Form Submission
Similar to registration, the login form has an event listener for form submission. It sends a POST request to the `/login` endpoint and processes the response to either log the user in or alert them of errors.

### Key Functions
- `submitLoginForm()`: Handles the login form submission and redirects the user based on the server's response.

## Gameplay Mechanics

### Switch Player
A simple mechanism to switch the current player from 'X' to 'O' and vice versa, facilitating turn-based gameplay.

### Cell Click Handling
When a game cell is clicked, its board and cell indices are sent to the server via a POST request to `/make_move`. The server's response determines the game's state update, including checking for a winner or a draw.

### Key Functions
- `onCellClick(event)`: Processes a click on a game cell, submits the move to the server, and updates the game state accordingly.

### Board Update
Updates the visual representation of the game board based on the current game state, marking cells as won and displaying player marks.

### Key Functions
- `updateBoard(boards)`: Updates the UI to reflect the current state of each mini-board within the game.

## Game Restart
Allows the player to restart the game by sending a POST request to `/restart_game`, resetting the game state and the UI.

### Key Functions
- Event Listener on `#restartButton`: Triggers the game restart process.

## Reset Board UI
Resets the UI elements of the game board to their initial state, clearing player marks and any 'won' class styling from cells.

### Key Functions
- `resetBoardUI()`: Clears the game board UI, preparing it for a new game or the continuation of a saved game.

---

This JavaScript functionality ensures a dynamic and interactive user experience for the Ultimate Tic-Tac-Toe game, handling user actions from registration and login to gameplay and game management.

![game_js_flow](gameJS.png)