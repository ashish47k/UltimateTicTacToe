import database

class UltimateTicTacToe:
    """
    Represents the game logic for Ultimate Tic Tac Toe.
    
    Attributes:
        boards (list of list of str): A 9x9 list representing the state of the entire game board.
        current_player (str): The player ('X' or 'O') whose turn it is.
        username (str): The username of the player.
        last_move (tuple): The last move made, as a tuple of (board_index, cell_index).
        next_eligible_mini_board (int): The index of the next mini-board that is eligible for play.
        mini_board_winners (list of str): A list tracking the winners of each mini-board.
    """    

    def __init__(self):
        """
        Initializes the game board, setting up for a new game.
        """    
        self.boards = [["" for _ in range(9)] for _ in range(9)]  # 9x9 board for simplicity
        self.current_player = 'X'  # Starting player
        self.username = None
        self.last_move = None  # Track the last move made (None initially)
        self.next_eligible_mini_board = None  # Track the next eligible mini-board (None means any board is eligible)
        self.mini_board_winners = [""] * 9  # Track winners of each mini-board

    def start_game(self, username):
        """
        Starts a new game with the specified username.
        
        Parameters:
            username (str): The username of the player starting the game.
        """    
        self.boards = [["" for _ in range(9)] for _ in range(9)]  # Reset the board
        self.current_player = 'X'
        self.username = username
        self.last_move = None
        self.next_eligible_mini_board = None
        self.mini_board_winners = [""] * 9  # Reset mini-board winners

    def restart_game(self):
        """
        Restarts the game, resetting the board and game state while keeping the same player.
        """    
        self.start_game(self.username)  # Utilize start_game for resetting to keep consistency

    def check_mini_board_winner(self, mini_board_index):
        """
        Checks if there is a winner on the specified mini-board.
        
        Parameters:
            mini_board_index (int): The index of the mini-board to check.
            
        Returns:
            str or None: The winner of the mini-board ('X' or 'O'), or None if there is no winner.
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
        
        return None  

    def check_overall_winner(self):
        """
        Checks if there is an overall winner of the game.
        
        Returns:
            str or None: The overall winner ('X' or 'O'), or None if there is no winner yet.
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

    def make_move(self, board_index, cell_index):
        """
        Attempts to make a move on the specified board and cell.
        
        Parameters:
            board_index (int): The index of the mini-board where the move is made.
            cell_index (int): The index of the cell within the mini-board where the move is made.
            
        Returns:
            dict: A dictionary indicating the success or failure of the move, and additional game state information.
        """

        # Validate if the move is in the correct mini-board according to the rules
        if self.next_eligible_mini_board is not None and board_index != self.next_eligible_mini_board:
            return {"success": False, "error": "Move must be made in the designated mini-board."}
        
        if self.boards[board_index][cell_index] != "":
            return {"success": False, "error": "Cell is already occupied."}
        
        # Make the move
        self.boards[board_index][cell_index] = self.current_player
        winner = self.check_mini_board_winner(board_index)
        
        if winner:
            self.mini_board_winners[board_index] = winner
            # If a mini-board is won, update all its cells to "WON" if they're empty
            for i in range(9):
                if self.boards[board_index][i] == "":
                    self.boards[board_index][i] = "WON"
        
        # Update next_eligible_mini_board based on the rules
        self.next_eligible_mini_board = cell_index if self.mini_board_winners[cell_index] == "" and not all(cell != "" for cell in self.boards[cell_index]) else None

        game_winner = self.check_overall_winner()
        if game_winner:
            return {"success": True, "gameWinner": game_winner, "boards": self.boards, "currentPlayer": self.current_player}

        self.current_player = 'O' if self.current_player == 'X' else 'X'
        return {"success": True, "currentPlayer": self.current_player, "boards": self.boards, "miniBoardWinners": self.mini_board_winners,"nextEligibleMiniBoard": self.next_eligible_mini_board}
