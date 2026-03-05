import sqlite3

def connect_db():
    """
    Establishes a connection to the database.
    
    Returns:
        sqlite3.Connection: A connection object to the database, or None if connection fails.
    """
    try:
        conn = sqlite3.connect('Ultimate_tic_tac_toe/user_info.db')
        return conn
    except sqlite3.Error as e:
        print("Error connecting to database:", e)
        return None

def register_user(username, password):
    """
    Registers a new user with the given username and password.
    
    Parameters:
        username (str): The username of the new user.
        password (str): The password of the new user.
    
    Returns:
        bool: True if registration is successful, False otherwise.
    """
    conn = connect_db()
    if conn is None:
        return 
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password, game_played, won, lost) VALUES (?, ?, 0, 0, 0)",
                       (username, password))
        conn.commit()
    except sqlite3.Error as e:
        print("Error registering player:", e)
    finally:
        conn.close()
        return True

def user_exists(username):
    """
    Checks if a user with the given username already exists.
    
    Parameters:
        username (str): The username to check.
    
    Returns:
        bool: True if the user exists, False otherwise.
    """
    conn = connect_db()
    if conn is None:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT username FROM users WHERE username = ?", (username,))
        return cursor.fetchone() is not None
    except sqlite3.Error as e:
        print("Error checking user existence:", e)
        return False
    finally:
        conn.close()

def verify_user(username, password):
    """
    Verifies a user's credentials.
    
    Parameters:
        username (str): The username of the user.
        password (str): The password of the user.
    
    Returns:
        bool: True if credentials are valid, False otherwise.
    """
    conn = connect_db()  
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None 

def update_user_stats(username, win):
    """
    Updates the game statistics for a user.
    
    Parameters:
        username (str): The username of the user.
        win (bool): A flag indicating whether the user won the game.
    """
    conn = connect_db()
    cursor = conn.cursor()
    if win:
        cursor.execute("UPDATE users SET won = won + 1, game_played = game_played + 1 WHERE username = ?", (username,))
    else:
        cursor.execute("UPDATE users SET lost = lost + 1, game_played = game_played + 1 WHERE username = ?", (username,))
    conn.commit()
    conn.close()

