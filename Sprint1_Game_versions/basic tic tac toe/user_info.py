from store import register_player, load_player

class User:

    def __init__(self):
        """
        initialize the class variables needed
        """
        self.player_id = ""
        self.password = ""
        self.games_played = 0
        self.won = 0
        self.lost = 0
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
        if player_id == None or player_id == "":
            raise IOError
        if password == None or password == "":
            raise IOError

        self.player_id = player_id
        self.password = password

    def load_player(self, player_id):
        """
        loads player info (games played, wins, loses etc)
        Raises:
            Standard IO errors if a player can't be loaded
        """
        info = load_player(player_id)
        self.player_id = info.get('player_id')
        self.password = info.get('password')
        self.games_played = info.get('games_played')
        self.won = info.get('won')
        self.lost = info.get('lost')

        if not (self.player_id or self.password or self.games_played or self.won or self.lost):
            raise IOError

    def increment_won(self):
        """
        Increments the number of games won
        """
        self.won += 1

    def increment_lost(self):
        """
        Increments the number of games loses
        """
        self.lost += 1

    def increment_played(self):
        """
        Increments the number of games played
        """
        self.games_played += 1

    def store(self):
        """
        Stores the user info into the database
        """
        register_player(self.player_id, self.password)
