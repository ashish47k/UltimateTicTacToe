<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Ultimate Tic Tac Toe</title>
    <link rel="stylesheet" href="/static/style.css"> <!-- Link to your CSS file -->
</head>
<body>
    <button id="restartButton" style="margin: 20px;">Restart Game</button>
    <a href = 'https://tictactoefree.com/ultimate-tic-tac-toe/rules'> Ultimate Tic Tac Toe Rules </a>
    <h1>Ultimate Tic Tac Toe</h1>
    <div id="ultimate-tic-tac-toe">
        <!-- Generate 9 mini-boards -->
        % for board_index in range(9):
        <div class="mini-board" id="board-{{board_index}}">
            <!-- Generate 9 cells for each mini-board -->
            % for cell_index in range(9):
            <div class="cell" id="cell-{{board_index}}-{{cell_index}}" data-board="{{board_index}}" data-cell="{{cell_index}}"></div>
            % end
        </div>
        % end
    </div>
    <script src="/static/game.js"></script>
</body>
</html>
