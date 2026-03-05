from game_store import register_user, user_exists, verify_user, update_user_stats

class User:
    @staticmethod
    def new_player(username, password):
        """
        Registers a new player with the given username and password.

        Args:
            username (str): The username of the new player.
            password (str): The password of the new player.

        Returns:
            tuple: A tuple containing a boolean indicating success or failure,
                   and a message describing the result.
        """
        # Check if username or password is empty
        if not username or not password:
            return False, "Username or password cannot be empty."
        
        # Check if the username already exists
        if user_exists(username):
            return False, "Username already exists."
        
        # Proceed with registration if the username doesn't exist
        success = register_user(username, password)
        if success:
            return True, "User successfully registered."
        else:
            return False, "Failed to register user."

    @staticmethod
    def authenticate_user(username, password):
        """
        Authenticates a user with the given username and password.

        Args:
            username (str): The username of the user.
            password (str): The password of the user.

        Returns:
            tuple: A tuple containing a boolean indicating success or failure,
                   and a message describing the result.
        """
        # Check if username or password is empty
        if not username or not password:
            return False, "Username or password cannot be empty."
        
        # Verify if the username and password match
        if verify_user(username, password):
            return True, "User successfully logged in."
        else:
            return False, "Username or password is incorrect."

    @staticmethod
    def update_player(username, win, draw):
        """
        Updates the statistics of a player with the given username.

        Args:
            username (str): The username of the player.
            win (int): The number of wins to update.
            draw (int): The number of draws to update.

        Returns:
            None
        """
        update_user_stats(username, win, draw)  # Assuming this function updates the user statistics
