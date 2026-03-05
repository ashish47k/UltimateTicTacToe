import store

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # Initialize the board as empty
        self.current_winner = None  # No winner at the start
        self.player1_id = None  # To store Player 1's ID
        self.player2_id = None  # To store Player 2's ID
        self.current_player = 'X'  # X starts by default

    def start_new_game(self, player1_id, player2_id):
        """Start a new game with players identified by their IDs."""
        self.board = [' ' for _ in range(9)]  # Reset the board
        self.current_winner = None  # Reset the winner
        self.player1_id = player1_id
        self.player2_id = player2_id
        self.current_player = 'X'  # Player 1 starts as 'X'

    def make_move(self, square, player_id):
        """Record a move on the board if valid, without checking for a winner."""
        # Determine the player's symbol based on their ID
        player_symbol = 'X' if player_id == self.player1_id else 'O'
        
        if self.board[square] == ' ':
            self.board[square] = player_symbol
            self.switch_player()  # Switch turns
            return True
        return False

    def switch_player(self):
        """Switch the current player."""
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_winner(self, gameState):
        """
        Analyze the game state to determine the winner or if the game should continue.
        
        Args:
        gameState (list): Current state of the game board as a list of strings ('X', 'O', or ' ').

        Returns:
        str: The ID of the winning player if there's a winner, 'Draw' if the game is a draw, 
             or None if the game should continue.
        """
        self.board = gameState  # Update the board with the current game state
        
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
            (0, 4, 8), (2, 4, 6)             # Diagonals
        ]
        
        for combo in winning_combinations:
            if all(self.board[i] == 'X' for i in combo):
                return 'X'
            elif all(self.board[i] == 'O' for i in combo):
                return 'O'

        if ' ' not in self.board:
            return 'Draw'

        return None
    
    # Hypothetical method in game_logic.py that checks for a win
    def check_for_win(self):
        winner = self.get_winner()  # Assume this method determines the winner if there is one
        if winner:
            loser = self.player1_id if winner == self.player2_id else self.player2_id
            store.update_player_history(winner, 'won')
            store.update_player_history(loser, 'lost')
        elif self.is_draw():  # Assume this method checks if the game is a draw
            store.update_player_history(self.player1_id, 'draw')
            store.update_player_history(self.player2_id, 'draw')
    
