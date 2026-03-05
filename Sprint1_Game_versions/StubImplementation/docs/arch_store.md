# Store component UML diagram
![img.png](../img/store.png)

# Game Database Management

This Python program manages a game database using SQLite3. It provides functionalities to create tables, load game and player data, update player statistics, register moves, register players, store games, remove players, and delete games.

## Features

1. **Database Creation**: The `create_table` function creates two tables in the SQLite3 database if they do not exist: `players` and `games`.

2. **Game Loading**: The `load_game` function loads game information like players, moves, etc. into a game_info list from the SQL database.

3. **Player Loading**: The `load_player` function loads player information like password, games won, games lost, and total games played into player_info from the database.

4. **Player Statistics Update**: The `update_won`, `update_lost`, and `update_played` functions update the count of matches won, lost, and played by a player in the database, respectively.

5. **Move Registration**: The `move` function stores players' moves in a list in the game database.

6. **Player Registration**: The `register_player` function registers a new player in the database.

7. **Game Storage**: The `store_game` function stores a new game in the database.

8. **Player Removal**: The `remove_player` function removes a player from the database.

9. **Game Deletion**: The `delete_game` function deletes a game from the database.

## Note

Some methods are currently stubs and do not perform any actions. They return either static values or the inputs passed to them.
