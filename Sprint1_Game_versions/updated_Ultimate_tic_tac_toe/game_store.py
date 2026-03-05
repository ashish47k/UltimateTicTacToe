# These lines are the sqlite3 shell command to create tables within a database
# Right now we are just focusing on the players table, such as adding players to table and loading player
# by using User class.

"""CREATE TABLE IF NOT EXISTS players (
    player_id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT,
    game_played INTEGER,
    won INTEGER,
    lost INTEGER
);

CREATE TABLE IF NOT EXISTS games (
    game_id INTEGER PRIMARY KEY,
    player1_id INTEGER,
    player2_id INTEGER,
    player1_moves TEXT,
    player2_moves TEXT,
    winner INTEGER,
    FOREIGN KEY(player1_id) REFERENCES players(player_id),
    FOREIGN KEY(player2_id) REFERENCES players(player_id)
);  """


import sqlite3


# Function to establish a connection to the database, We have to ensure that
# we are always connected to the database before manipulating any data from the table.


def connect_to_database():
    try:
        conn = sqlite3.connect('gamedatabase.db')
        return conn
    except sqlite3.Error as e:
        print("Error connecting to database:", e)
        return None


def register_player(username, password):
    """
    Register a new player in the database.

    Args:
        username: name of the player.
        password: Password of the player.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO players (username, password, game_played, won, lost) VALUES (?, ?, 0, 0, 0)",
                       (username, password))
        conn.commit()
    except sqlite3.Error as e:
        print("Error registering player:", e)
    finally:
        conn.close()


def update_playah(username, info):
    """
    Update the player's information in the database.

    Args:
        username: ID of the player to be updated.
        info: Dictionary containing the updated player information.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE players SET password=?, game_played=?, won=?, lost=? WHERE username=?",
                       (info['password'], info['game_played'], info['won'], info['lost'], username))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating player:", e)
    finally:
        conn.close()


def load_game(game_id):
    """
    Load the game information like players, moves etc. into game_info list from  sql database.

    Args:
        game_id: ID of the game to load.
    Returns:
        A dictionary containing the game information.
    """

    conn = connect_to_database()
    if conn is None:
        return None

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM games WHERE game_id=?", (game_id,))
        game_data = cursor.fetchone()
    except sqlite3.Error as e:
        print("Error loading game:", e)
        conn.close()
        return None
    finally:
        conn.close()

    if game_data:
        return {
            'game_id': game_data[0],
            'player1_id': game_data[1],
            'player2_id': game_data[2],
            'player1_moves': game_data[3],
            'player2_moves': game_data[4],
            'winner': game_data[5]
        }
    else:
        return None


def load_player(username):
    """
    Load the player information like password, won, lost, games into player_info from the database.

    Args:
        player_id: ID of the player to load.
    Returns:
        A dictionary containing the player information.
    """

    conn = connect_to_database()
    if conn is None:
        return None

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM players WHERE username=?", (username,))
        player_data = cursor.fetchone()
    except sqlite3.Error as e:
        print("Error loading player:", e)
        conn.close()
        return None
    finally:
        conn.close()

    if player_data:
        return {
            'player_id': player_data[0],
            'username': player_data[1],
            'password': player_data[2],
            'game_played': player_data[3],
            'won': player_data[4],
            'lost': player_data[5]
        }
    else:
        return None


def update_won(username):
    """
    Update the count of won matches for a player in the database.

    Args:
        player_id: ID of the player whose won match count needs to be updated.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE players SET won = won + 1 WHERE username=?", (username,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating won count:", e)
    finally:
        conn.close()


def update_lost(username):
    """
    Update the count of lost matches for a player in the database.

    Args:
        player_id: ID of the player whose lost match count needs to be updated.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE players SET lost = lost + 1 WHERE username=?", (username,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating lost count:", e)
    finally:
        conn.close()


def update_played(username):
    """
    Update the count of matches played by a player in the database.

    Args:
        player_id: ID of the player whose match count needs to be updated.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE players SET game_played = games_played + 1 WHERE username=?", (username,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating games played count:", e)
    finally:
        conn.close()


def move(game_id, player_id, index):
    """
    Store players' move in the game database.

    Args:
        game_id: ID of the game.
        player_id: ID of the player.
        index: Position of the player's move in the tic-tac-toe board.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE games SET player{}_moves = ? WHERE game_id=?".format(player_id), (index, game_id))
        conn.commit()
    except sqlite3.Error as e:
        print("Error storing move:", e)
    finally:
        conn.close()


def store_game(game_id, player1_id, player2_id, winner=None):
    """
    Store a new game in the database.

    Args:
        game_id: ID of the game.
        player1_id: ID of the first player.
        player2_id: ID of the second player.
        winner: ID of the winner player, if any.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO games (game_id, player1_id, player2_id, player1_moves, player2_moves, winner) "
                       "VALUES (?, ?, ?, '', '', ?)",
                       (game_id, player1_id, player2_id, winner))
        conn.commit()
    except sqlite3.Error as e:
        print("Error storing game:", e)
    finally:
        conn.close()


def remove_player(username):
    """
    Remove a player from the database.

    Args:
        player_id: ID of the player to be removed.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM players WHERE player_id=?", (username,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error removing player:", e)
    finally:
        conn.close()


def delete_game(game_id):
    """
    Delete a game from the database.

    Args:
        game_id: ID of the game to be deleted.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM games WHERE game_id=?", (game_id,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error deleting game:", e)
    finally:
        conn.close()
