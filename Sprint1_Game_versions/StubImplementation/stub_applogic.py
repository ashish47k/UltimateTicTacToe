import Stub_store
import Stub_user_info

class Game:
    def __init__(self):
        """
        Initialize the Ultimate Tic Tac Toe game.
        """
        self.board = ['.'] * 81
        self.current_player = 'X'
        self.game_over = False

    def make_move(self, player: User, row: int, col: int):
        """
        Make a move on the game board.

        Args:
            player (User): The player making the move ('X' or 'O').
            row (int): The row index of the move.
            col (int): The column index of the move.

        Returns:
            None
        """
        pass

    def check_valid(self, row: int, col: int):
        """
                Check if a move is valid.

                Args:
                    row (int): The row index of the move.
                    col (int): The column index of the move.

                Returns:
                    bool: True if the move is valid, False otherwise.
                """
        pass

    def check_draw(self):
        """
                Check if the game has ended in a draw.

                Returns:
                    bool: True if the game is a draw, False otherwise.
                """
        pass

    def update_box_won(self):
        """
                Update the status of sub-boxes (whether they are won or not).
                """
        pass

    def evaluate_sub_box(self, box_str: str, player: User):
        """
                Evaluate the score of a sub-box for a given player.

                Args:
                    box_str (str): The string representation of the sub-box.
                    player (User): The player to evaluate the score for ('X' or 'O').

                Returns:
                    int: The score of the sub-box for the specified player.
                """
        pass

    def evaluate(self, state: str, last_move: int, player: User):
        """
                Evaluate the overall score of the game for a given player.

                Args:
                    state (str): The current state of the game.
                    last_move (int): The index of the last move made.
                    player (User): The player to evaluate the score for ('X' or 'O').

                Returns:
                    int: The overall score of the game for the specified player.
                """
        pass

    def updateMove(player: User, row: int, column: int):
        """
        Update the move made by a player.

        Args:
            player (User): The player making the move.
            row (int): The row index of the move.
            column (int): The column index of the move.

        Returns:
            None
        """
        pass

    def check_win(player: User):
        """
        Check if the specified player has won the game.

        Args:
            player (User): The player to check for win.

        Returns:
            bool: True if the player has won, False otherwise.
        """
        pass

    def saveGame(self):
        """
        Save the current game state.
        """
        pass

    def exitGame(self):
        """
        Exit the current game.
        """
        pass