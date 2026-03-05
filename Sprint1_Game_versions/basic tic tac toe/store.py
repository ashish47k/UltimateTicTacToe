import sqlite3


# Function to establish a connection to the database
def connect_to_database():
    try:
        conn = sqlite3.connect('game_database.db')
        return conn
    except sqlite3.Error as e:
        print("Error connecting to database:", e)
        return None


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


def load_player(player_id):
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
        cursor.execute("SELECT * FROM players WHERE player_id=?", (player_id,))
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
            'password': player_data[1],
            'games_played': player_data[2],
            'won': player_data[3],
            'lost': player_data[4]
        }
    else:
        return None


def update_won(player_id):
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
        cursor.execute("UPDATE players SET won = won + 1 WHERE player_id=?", (player_id,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating won count:", e)
    finally:
        conn.close()


def update_lost(player_id):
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
        cursor.execute("UPDATE players SET lost = lost + 1 WHERE player_id=?", (player_id,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating lost count:", e)
    finally:
        conn.close()


def update_played(player_id):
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
        cursor.execute("UPDATE players SET games_played = games_played + 1 WHERE player_id=?", (player_id,))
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


def register_player(player_id, password):
    """
    Register a new player in the database.

    Args:
        player_id: ID of the player.
        password: Password of the player.
    """

    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO players (player_id, password, games_played, won, lost) VALUES (?, ?, 0, 0, 0)",
                       (player_id, password))
        conn.commit()
    except sqlite3.Error as e:
        print("Error registering player:", e)
    finally:
        conn.close()
        return True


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


def remove_player(player_id):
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
        cursor.execute("DELETE FROM players WHERE player_id=?", (player_id,))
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


def get_player_name(player_id):
    """
    Retrieve the name of a player based on their ID.

    Args:
        player_id: The ID of the player.

    Returns:
        The name of the player or None if not found.
    """
    conn = connect_to_database()
    if conn is None:
        return None

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM players WHERE player_id=?", (player_id,))
        name = cursor.fetchone()
        if name:
            return name[0]
    except sqlite3.Error as e:
        print(f"Error retrieving player name: {e}")
    finally:
        conn.close()

    return None


def update_player_history(player_id, result):
    """
    Update the player's history based on the game result.

    Args:
        player_id: ID of the player.
        result: Result of the game ('win', 'loss', or 'draw').
    """
    conn = connect_to_database()
    if conn is None:
        return

    try:
        cursor = conn.cursor()
        if result == 'win':
            cursor.execute("UPDATE players SET won = won + 1 WHERE player_id=?", (player_id,))
        elif result == 'loss':
            cursor.execute("UPDATE players SET lost = lost + 1 WHERE player_id=?", (player_id,))
        elif result == 'draw':
            cursor.execute("UPDATE players SET draws = draws + 1 WHERE player_id=?", (player_id,))
        conn.commit()
    except sqlite3.Error as e:
        print("Error updating player history:", e)
    finally:
        conn.close()
