import sqlite3


def create_table():
    """
    Create tables in the database if they do not exist.
    """
    conn = sqlite3.connect('game_database.db')
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS players
                   (player_id INTEGER PRIMARY KEY, password INTEGER, games_played INTEGER, won INTEGER, lost INTEGER)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS games
                   (game_id INTEGER PRIMARY KEY, player1_id INTEGER, player2_id INTEGER, player1_moves INTEGER, 
                    player2_moves INTEGER,
                    FOREIGN KEY(player1_id) REFERENCES players(player_id),
                    FOREIGN KEY(player2_id) REFERENCES players(player_id))''')
    conn.commit()
    conn.close()


def load_game(game):
    """
    Load the game information like players, moves etc. into game_info list from  sql database.

    Args:
        game: Game object has the ID of the game and the list game_info.

    Raises:
        Standard IO errors if quiz cannot be loaded properly

    Note: This method is currently a stub and does not perform any actions.
    """

    # we can create add method for game class
    game.game_info.append("Not implemented")


def load_player(player):
    """
    Load the player information like password, won, lost, games into player_info from the database.

    Args:
        player: Player object has the ID of the player
    Raises:
        Standard IO errors if quiz cannot be loaded properly

    Note: This method is currently a stub and does not perform any actions.
    """

    # a same thing can be done to player class like load_game()
    player.player_info.append("Not Implemented")


def update_won(player):
    """
    Update the count of won matches for a player in the database.

    Args:
        player (Player): The player object whose won match count needs to be updated.
    """
    return 0


def update_lost(player):
    """
    Update the count of lost matches for a player in the database.

    Args:
        player (Player): The player object whose lost match count needs to be updated.
    """
    return 0


def update_played(player):
    """
    Update the count of matches played by a player in the database.

    Args:
        player (Player): The player object whose match count needs to be updated.
    """
    return 0


def move(game, player_id, index):
    """
        store players' move in a list, in the game database

        Args:
            game: Game object to identify for which game we are doing the moves.
            player_id: Player object for which we add the move.
            index(int): position of the player's move in the tic-tac-toe board.
        Raises:
            Standard IO errors if the move in not integer.

        Note: This method is currently a stub and does not perform any actions.
        """

    return index


def register_player(player_id, password):
    """
    Register a new player in the database.

    Args:
        player_id (int): The ID of the player.
        password (int): The password of the player.
    Raises:
        Standard IO errors if player cannot be stored properly

    """

    return player_id


def store_game(game_id, player1_id, player2_id, winner=None):
    """
    Store a new game in the database.

    Args:
        game_id (int): The ID of the game.
        player1_id (int): The ID of the first player.
        player2_id (int): The ID of the second player.
        winner(int) : the name of the player with their id
    Raises:
        Standard IO errors if game cannot be stored properly
    """

    return game_id


def remove_player(player_id):
    """
    Remove a player from the database.

    Args:
        player_id (int): The ID of the player to be removed.
    Raises:
        IOError: if the player cannot be destroyed.
    """

    return player_id


def delete_game(game_id):
    """
    Delete a game from the database.

    Args:
        game_id (int): The ID of the game to be deleted.
    Raises:
        IOError: if the game cannot be destroyed.
    """

    return game_id
