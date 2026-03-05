from game_store import register_player, load_player, update_playah


class User:

    def __init__(self):
        """
        initialize the class variables needed
        """
        self.player_id = None
        self.username = ""
        self.password = ""
        self.game_played = 0
        self.won = 0
        self.lost = 0

    @staticmethod
    def authenticate_user(username, password):
        """
        Authenticates the user with the provided player_id and password.
        Returns a tuple (success, message).
        """
        try:
            info = load_player(username)
            if info['password'] == password:
                return True, "Authentication successful."
            else:
                return False, "Incorrect password."
        except IOError:
            return False, "User not found."

    @staticmethod
    def new_player(username, password):
        """
        Creates a new player with the provided player_id and password.
        Returns a tuple (success, message).
        """
        try:
            register_player(username, password)
            return True, "User registered successfully."
        except IOError:
            return False, "Failed to register user."

    @staticmethod
    def update_player(username, win):
        """
        Updates the player's statistics based on the game outcome.
        """
        try:
            info = load_player(username)
            if win:
                info['won'] += 1
            else:
                info['lost'] += 1
            info['game_played'] += 1
            update_playah(username, info)
        except IOError:
            pass  # Handle error or logging here if necessary
