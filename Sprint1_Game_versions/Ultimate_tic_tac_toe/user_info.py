from database import register_user, user_exists, verify_user, update_user_stats
class User:
    @staticmethod
    def new_player(username, password):
        """
        Registers a new player with the given username and password.

        Parameters:
        - username (str): The username of the new player.
        - password (str): The password for the new player.

        Returns:
        - (bool, str): Tuple containing a boolean indicating the success of the operation
          and a message describing the outcome of the registration attempt.
        """    
        if not username or not password:
            return False, "Username or password cannot be empty."
        
        if user_exists(username):
            return False, "Username already exits"
        
        # Proceed with registration if the username doesn't exist
        success = register_user(username, password)
        if success:
            return True, "User successfully registered."
        else:
            return False, "Failed to register user."    
            
    @staticmethod
    def authenticate_user(username, password):
        """
        Authenticates a user based on the provided username and password.

        Parameters:
        - username (str): The username of the player attempting to log in.
        - password (str): The password of the player attempting to log in.

        Returns:
        - (bool, str): Tuple containing a boolean indicating the success of the authentication
          and a message describing the outcome.
        """
        if not username or not password:
            return False, "Username or password cannot be empty."
        if verify_user(username, password):
            return True, "User successfully login"
        else:
            return False, "Username or password wrong"

    @staticmethod
    def update_player(username, win):
        """
        Updates the player's game statistics in the database.

        Parameters:
        - username (str): The username of the player whose statistics are being updated.
        - win (bool): A boolean indicating whether the player won or lost the game.

        Returns:
        - None
        """    
        update_user_stats(username, win)
        


