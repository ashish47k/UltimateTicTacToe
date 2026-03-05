# Dynamic UI Components Architectural Document

## Overview
The Dynamic UI Components module aims to enhance the flexibility and adaptability of the user interface for the Ultimate Tic Tac Toe game. It achieves this by utilizing modular and templating approaches to create dynamic UI elements that respond to different game states and interactions.

## Proposed Changes
### Former Components
- **game.js**: Previously contained the JavaScript code responsible for handling user interactions, such as registration, login, making moves, and restarting the game.
- **game_board.tpl**: Previously served as the HTML template for rendering the game board and associated UI elements.

### Refactoring Strategy
Implement Dynamic UI: Develop frontend components to dynamically adjust based on the game being played, ensuring a consistent user experience across different games.

## Detailed Changes
### Modularization
1. **Authentication Module**: Handles user registration and login functionalities separately.
2. **Game Logic Module**: Manages game state, moves, and game restart functionality.
3. **UI Update Module**: Updates the UI based on game state changes and user interactions.

### Templating
1. **Dynamic Board Generation**: Utilizes template loops to generate the 9 mini-boards and their respective cells dynamically.
2. **Game State Visualization**: Incorporates visual cues such as highlighting won mini-boards to indicate game progress and results.

### Authentication Module
- **Responsibilities**:
  - Manage user registration and login.
  - Handle server-side interactions for authentication.
- **Components**:
  - `registerForm` and `loginForm` for user input.
  - `submitRegistrationForm()` and `submitLoginForm()` functions for form submission.
- **Interactions**:
  - Alerts user on successful registration/login or any errors encountered.

### Game Logic Module
- **Responsibilities**:
  - Manage the game state, including mini-boards, cells, and player turns.
  - Handle moves, check for game-winning conditions, and facilitate game restart.
- **Components**:
  - `currentPlayer` variable to track the current player.
  - `switchPlayer()` function to alternate between X and O.
  - `onCellClick()` function to handle user clicks on cells.
- **Interactions**:
  - Updates the game board based on user moves and game results.
  - Alerts users of game outcomes (e.g., winner or draw).

### UI Update Module
- **Responsibilities**:
  - Dynamically update the UI based on game state changes and user interactions.
  - Handle visual cues to enhance user experience.
- **Components**:
  - `updateBoard()` function to update cell values and highlight won mini-boards.
  - `resetBoardUI()` function to reset the board and remove visual cues after game restart.
- **Interactions**:
  - Renders the game board dynamically using templating techniques.
  - Manages visual feedback to users regarding game progress and results.

## Conclusion
The Dynamic UI Components module enhances the flexibility and maintainability of the Ultimate Tic Tac Toe game's user interface. By modularizing functionality and incorporating templating approaches, the module enables seamless adaptation to different game states and interactions, providing an improved user experience.