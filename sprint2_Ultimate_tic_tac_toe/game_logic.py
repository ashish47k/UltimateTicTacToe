from game_store import update_player1_moves, update_player2_moves


class UltimateTicTacToe:
    def __init__(self):
        """
        Initialize the Ultimate Tic-Tac-Toe game.

        Attributes:
            boards (list): A 9x9 list representing the main game board.
            current_player (str): The current player ('X' or 'O').
            username (str): The username of the player.
            last_move (tuple): The last move made by the player.
            next_eligible_mini_board (int): The index of the next eligible mini-board.
            mini_board_winners (list): A list to track winners of each mini-board.
        """
        self.boards = [["" for _ in range(9)] for _ in range(9)]  # 9x9 board for simplicity
        self.current_player = 'X'  # Starting player
        self.username = None
        self.last_move = None  # Track the last move made (None initially)
        self.next_eligible_mini_board = None  # Track the next eligible mini-board (None means any board is eligible)
        self.mini_board_winners = [""] * 9  # Track winners of each mini-board

    def start_game(self, username):
        """
        Start a new game.

        Args:
            username (str): The username of the player.
        """
        self.boards = [["" for _ in range(9)] for _ in range(9)]  # Reset the board
        self.current_player = 'X'
        self.username = username
        self.last_move = None
        self.next_eligible_mini_board = None
        self.mini_board_winners = [""] * 9  # Reset mini-board winners

    def restart_game(self):
        """Restart the current game."""
        self.start_game(self.username)  # Utilize start_game for resetting to keep consistency

    def check_mini_board_winner(self, mini_board_index):
        """
        Check if there is a winner in the specified mini-board.

        Args:
            mini_board_index (int): The index of the mini-board to check.

        Returns:
            str or None: The winner ('X' or 'O') if there is one, else None.
        """
        board = self.boards[mini_board_index]
        # Check rows and columns
        for i in range(3):
            if board[i*3] == board[i*3+1] == board[i*3+2] != "":
                return board[i*3]
            if board[i] == board[i+3] == board[i+6] != "":
                return board[i]

        # Check diagonals
        if board[0] == board[4] == board[8] != "":
            return board[0]
        if board[2] == board[4] == board[6] != "":
            return board[2]

        return None  # No winner yet

    def check_overall_winner(self):
        """
        Check if there is an overall winner in the game.

        Returns:
            str or None: The overall winner ('X' or 'O') if there is one, else None.
        """
        winners = self.mini_board_winners
        # Check rows, columns, and diagonals
        for i in range(3):
            if winners[i*3] == winners[i*3+1] == winners[i*3+2] != "":
                return winners[i*3]
            if winners[i] == winners[i+3] == winners[i+6] != "":
                return winners[i]

        if winners[0] == winners[4] == winners[8] != "":
            return winners[0]
        if winners[2] == winners[4] == winners[6] != "":
            return winners[2]

        return None  # No overall winner yet

    def check_for_draw(self):
        """
        Check if the game is a draw.

        Returns:
            bool: True if the game is a draw, else False.
        """
        # Check if all mini-boards are either won or completely filled
        for board in self.boards:
            if any(cell == "" for cell in board):
                return False  # Found an empty cell, not a draw yet

        # Check if there is an overall winner
        if self.check_overall_winner() is not None:
            return False  # There is an overall winner, so it's not a draw

        return True

    def make_move(self, board_index, cell_index, game_id):
        """
        Make a move in the game.

        Args:
            board_index (int): The index of the mini-board where the move is to be made.
            cell_index (int): The index of the cell in the mini-board where the move is to be made.
            game_id (int): The ID of the game.

        Returns:
            dict: A dictionary containing information about the move and the game state.
        """
        # Validate if the move is in the correct mini-board according to the rules
        if self.next_eligible_mini_board is not None and board_index != self.next_eligible_mini_board:
            return {"success": False, "error": "Move must be made in the designated mini-board."}

        if self.boards[board_index][cell_index] != "":
            return {"success": False, "error": "Cell is already occupied."}

        # Make the move
        self.boards[board_index][cell_index] = self.current_player
        player_moves = []
        player_moves.append([board_index,cell_index])

        if self.current_player == 'X':
            update_player1_moves(game_id, player_moves)
        else:
            update_player2_moves(game_id, player_moves)

        winner = self.check_mini_board_winner(board_index)


        if winner:
            self.mini_board_winners[board_index] = winner
            # If a mini-board is won, update all its cells to "WON" if they're empty
            for i in range(9):
                if self.boards[board_index][i] == "":
                    self.boards[board_index][i] = "WON"

        # Update next_eligible_mini_board based on the rules
        self.next_eligible_mini_board = cell_index if self.mini_board_winners[cell_index] == "" and not all(cell != "" for cell in self.boards[cell_index]) else None

        if self.check_for_draw():
            return{"success": True, "draw": True, "boards": self.boards, "currentPlayer": self.current_player}


        game_winner = self.check_overall_winner()
        if game_winner:
            return {"success": True, "gameWinner": game_winner, "boards": self.boards, "currentPlayer": self.current_player}

        self.current_player = 'O' if self.current_player == 'X' else 'X'
        return {"success": True, "currentPlayer": self.current_player, "boards": self.boards, "miniBoardWinners": self.mini_board_winners,"nextEligibleMiniBoard": self.next_eligible_mini_board}
