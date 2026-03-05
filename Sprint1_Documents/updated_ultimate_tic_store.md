# Game Database updated_Ultimate_tic_tac_toe/game_store.py

## Difference between Ultimate_tic_tac_toe/database.py and  updated_Ultimate_tic_tac_toe/game_store.py is : 
- updated_Ultimate_tic_tac_toe/game_store.py has methods as described in stub_store.py. this extra methods will be used in the future for more complex database manipulation
- As we needed to separate concerns, this updated_Ultimate_tic_tac_toe/game_store.py more methods for player data manipulation and as well as game data.


## Introduction
This Python script is designed to manage a SQLite database for a simple game system. It includes functions for registering players, updating player information, storing game data, and handling game moves. The script interacts with a SQLite database named "gamedatabase.db" containing two tables: "players" and "games". The "players" table stores player information such as username, password, games played, wins, and losses. The "games" table stores information about each game, including the players involved, their moves, and the winner.

## Key Functions

1. **connect_to_database():**
   - Establishes a connection to the SQLite database "gamedatabase.db".

2. **register_player(username, password):**
   - Registers a new player by inserting their username, password, and initializing game statistics (games played, wins, losses) into the "players" table.

3. **update_player(username, info):**
   - Updates a player's information in the "players" table based on the provided username.
   - Allows updating password, games played, wins, and losses.

4. **load_game(game_id):**
   - Loads information about a specific game from the "games" table based on the game ID.
   - Retrieves data such as player IDs, moves made by each player, and the winner.

5. **load_player(username):**
   - Loads information about a specific player from the "players" table based on the username.
   - Retrieves data such as player ID, username, password, games played, wins, and losses.

6. **update_won(username), update_lost(username), update_played(username):**
   - Update the counts of won, lost, and played matches for a player in the "players" table based on the provided username.

7. **move(game_id, player_id, index):**
   - Stores a player's move in the "games" table for a specific game based on the game ID and player ID.
   - Updates the respective player's moves field with the provided move index.

8. **store_game(game_id, player1_id, player2_id, winner=None):**
   - Stores a new game in the "games" table with provided game ID, player IDs, and winner (if any).

9. **remove_player(username):**
   - Removes a player from the "players" table based on the provided username.

10. **delete_game(game_id):**
    - Deletes a game from the "games" table based on the provided game ID.

## Conclusion
This script provides essential functionalities to manage player registration, game data storage, and player/game information retrieval and updating in a SQLite database. It can serve as a foundation for building more complex game management systems or applications involving player statistics and game histories.