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

def connect_db():
    """
    Connects to the SQLite database.

    Returns:
        sqlite3.Connection: A connection object to the database.
    """
    try:
        conn = sqlite3.connect('sprint2_Ultimate_tic_tac_toe/user_info.db')
        return conn
    except sqlite3.Error as e:
        print("Error connecting to database:", e)
        return None

def register_user(username, password):
    """
    Registers a new user in the database.

    Args:
        username (str): The username of the new user.
        password (str): The password of the new user.

    Returns:
        bool: True if the registration is successful, False otherwise.
    """
    conn = connect_db()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO players (username, password, game_played, won, lost) VALUES (?, ?, 0, 0, 0)",
                       (username, password))
        conn.commit()
    except sqlite3.Error as e:
        print("Error registering player:", e)
        return False
    finally:
        conn.close()
        return True

def user_exists(username):
    """
    Checks if a user already exists in the database.

    Args:
        username (str): The username to check.

    Returns:
        bool: True if the user exists, False otherwise.
    """
    conn = connect_db()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT username FROM players WHERE username = ?", (username,))
        return cursor.fetchone() is not None
    except sqlite3.Error as e:
        print("Error checking user existence:", e)
        return False
    finally:
        conn.close()

def verify_user(username, password):
    """
    Verifies a user's credentials.

    Args:
        username (str): The username of the user.
        password (str): The password of the user.

    Returns:
        bool: True if the credentials are correct, False otherwise.
    """
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM players WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None 

def update_user_stats(username, win, draw):
    """
    Updates the statistics of a player.

    Args:
        username (str): The username of the player.
        win (int): The number of wins to update.
        draw (int): The number of draws to update.

    Returns:
        None
    """
    conn = connect_db()
    cursor = conn.cursor()
    if draw:
        cursor.execute("UPDATE players SET game_played = game_played + 1 WHERE username = ?", (username,))
    elif win:
        cursor.execute("UPDATE players SET won = won + 1, game_played = game_played + 1 WHERE username = ?", (username,))
    else:
        cursor.execute("UPDATE players SET lost = lost + 1, game_played = game_played + 1 WHERE username = ?", (username,))
    conn.commit()
    conn.close()


def insert_new_game(player1, player2):
    """
    Insert a new game into the database.

    Args:
        player1 (int): The ID of player 1.
        player2 (int): The ID of player 2.

    Returns:
        int: The automatically assigned game ID.
    """
    conn = connect_db()
    c = conn.cursor()
    c.execute('''
        INSERT INTO games (player1_id, player2_id, player1_moves, player2_moves, winner)
        VALUES (?, ?, NULL, NULL, NULL)
    ''', (player1, player2))
    conn.commit()
    game_id = c.lastrowid  # Get the automatically assigned game ID
    conn.close()
    print("current game id:", game_id)
    return game_id



def update_player1_moves(game_id, moves):
    """
    Update the moves of player 1 for a specific game.

    Args:
        game_id (int): The ID of the game for which moves are to be updated.
        moves (list): The moves made by player 1, stored as a list.

    Returns:
        None
    """
    conn = connect_db()
    c = conn.cursor()

    moves = moves[0]
    
    c.execute('''
        SELECT player1_moves FROM games WHERE game_id = ?
    ''', (game_id,))
    
    row = c.fetchone()
    if row is not None:
        current_moves = row[0]  # Fetch the first row and access the player1_moves column
        print("Current moves:", current_moves)
        
        if current_moves is not None:
            exist_moves = current_moves.split(',')
            # Split each move on the colon to extract the two numbers
            moves_2d_list = [list(map(int, move.split(':'))) for move in exist_moves]
            moves_2d_list.append(moves)
            moves_str = ','.join(':'.join(map(str, move)) for move in moves_2d_list)
        else:
            moves_str = ':'.join(map(str, moves))

        # Update player1_moves for the specified 
        c.execute('''
            UPDATE games SET player1_moves = ? WHERE game_id = ?
        ''', (moves_str, game_id))
        conn.commit()
    else:
        print("No game found with game_id:", game_id)

    conn.close()
    
    
def update_player2_moves(game_id, moves):
    """
    Update the moves of player 2 for a specific game.

    Args:
        game_id (int): The ID of the game for which moves are to be updated.
        moves (list): The moves made by player 1, stored as a list.

    Returns:
        None
    """
    conn = connect_db()
    c = conn.cursor()

    moves = moves[0]
    
    c.execute('''
        SELECT player2_moves FROM games WHERE game_id = ?
    ''', (game_id,))
    
    row = c.fetchone()
    if row is not None:
        current_moves = row[0]  # Fetch the first row and access the player1_moves column
        print("Current moves:", current_moves)
        
        if current_moves is not None:
            exist_moves = current_moves.split(',')
            # Split each move on the colon to extract the two numbers
            moves_2d_list = [list(map(int, move.split(':'))) for move in exist_moves]
            moves_2d_list.append(moves)
            moves_str = ','.join(':'.join(map(str, move)) for move in moves_2d_list)
        else:
            moves_str = ':'.join(map(str, moves))

        # Update player2_moves for the specified 
        c.execute('''
            UPDATE games SET player2_moves = ? WHERE game_id = ?
        ''', (moves_str, game_id))
        conn.commit()
    else:
        print("No game found with game_id:", game_id)

    conn.close()    


def get_game_by_id(game_id):
    """
    Retrieves a game from the database by its ID.

    Args:
        game_id (int): The ID of the game to retrieve.

    Returns:
        tuple: A tuple containing game information if found, None otherwise.
    """
    conn = sqlite3.connect('user_info.db')
    c = conn.cursor()
    c.execute('''
        SELECT * FROM games WHERE game_id = ?
    ''', (game_id,))
    game = c.fetchone()
    conn.close()
    return game


if __name__ == '__main__':
    
    # These are for testing
    #print(insert_new_game("Anthony","Tony"))

    '''moves = [[4, 4]]
    moves_str = ':'.join(map(str, moves[0]))
    print(moves_str)'''
    
    #update_player1_moves(1,[1, 3] )
    #update_player1_moves(5, [[4, 4]])
    #update_player1_moves(5, [[5, 4]])'''