Stub Implementation:

    class User:

        def __init__(self):
            """
            initialize the class variables needed
            """
            self.player_id = ""
            self.password = ""
            self.player_info = [0, 0, 0, 0, 0]

        def new_player(self, player_id, password):
            """
            creates a new player by initializing it fields
            Args:
                player_id: The ID is used to initialize the players id
                password: The password associated with the user
            Raises:
                Standard IO errors if expectations of field aren't met
            """
            pass

        def load_player(self):
            """
            loads player info (games played, wins, loses etc)
            Raises:
                Standard IO errors if a player can't be loaded
            """
            pass

        def increment_won(self):
            """
            Increments the number of games won
            """
            pass

        def increment_lost(self):
            """
            Increments the number of games loses
            """
            pass

        def increment_played(self):
            """
            Increments the number of games played
            """
            pass
        def store(self):
            """
            Stores the user info into the database 
            """
The class manages creating the data the user produces when playing the game. The serever imports the class to get access to it methods and fields, so that it is able to send the info the the store module, applogic functions use this class to increment the wins, losses, or ties and games played.
