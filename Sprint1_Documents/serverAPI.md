
# Ultimate Tic Tac Toe Server API Documentation

This document outlines the API for the Ultimate Tic Tac Toe game server, implemented using the Bottle framework and Beaker middleware for session management. The server handles static files, user authentication, game actions, and serves web pages.

## Setup

To run the server, ensure you have Bottle and Beaker installed in your Python environment. You can start the server with the following command:

\`\`\`sh
python serverAPI.py
\`\`\`

The server will listen on \`localhost\` port \`8080\`.

## API Endpoints

### Serving Static Files

**Endpoint**: \`GET /static/<filename>\`

Serves static files (CSS, JS, images) from the \`static\` directory.

### Home Page

**Endpoint**: \`GET /\`

Displays the login page by returning the \`login.tpl\` template.

### User Login

**Endpoint**: \`POST /login\`

- **Inputs**: Form data with \`username\` and \`password\`.
- **Outputs**: JSON object with \`success\`: boolean and either \`redirect\`: URL on success or \`message\`: error message on failure.

### User Registration

**Endpoint**: \`GET /register\`

Displays the registration page by returning the \`register.tpl\` template.

**Endpoint**: \`POST /register\`

- **Inputs**: Form data with \`username\` and \`password\`.
- **Outputs**: JSON object with \`success\`: boolean and either \`redirect\`: URL on success or \`message\`: error message on failure.

### Game Board

**Endpoint**: \`GET /game_board\`

Displays the game board by returning the \`game_board.tpl\` template.

### Make Move

**Endpoint**: \`POST /make_move\`

- **Inputs**: JSON object with \`board_index\` and \`cell_index\`.
- **Outputs**: JSON object with \`success\`: boolean, \`currentPlayer\`, \`boards\`, and optionally \`gameWinner\`.

### Restart Game

**Endpoint**: \`POST /restart_game\`

- **Outputs**: JSON object with \`success\`: boolean and \`message\`: "Game has been restarted".

## Additional Information

- User sessions are managed through Beaker middleware, enabling state persistence across requests.
- The game logic is handled within the \`UltimateTicTacToe\` class, with details not shown in this API documentation.
- User authentication and management are facilitated by the \`User\` class, which interfaces with a user database for login and registration functionality.

