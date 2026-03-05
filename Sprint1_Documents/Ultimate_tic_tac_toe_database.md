# Database Interaction Documentation

This document provides an overview of the database interaction functions defined in `database.py`. These functions facilitate operations on a SQLite database, including user registration, authentication, and statistics updates.

## Database Setup

The database consists of a `users` table with the following schema:

- `username`: The user's username.
- `password`: The user's password.
- `game_played`: The number of games played by the user.
- `won`: The number of games won by the user.
- `lost`: The number of games lost by the user.

## Functions

### `connect_db()`

Establishes a connection to the SQLite database (`user_info.db`) and returns the connection object.

- **Returns**: A connection object to the database, or `None` if an error occurs.

### `register_user(username, password)`

Registers a new user with the given username and password.

- **Parameters**:
  - `username` (str): The username of the new user.
  - `password` (str): The password for the new user.
- **Returns**: `True` if registration is successful, `False` otherwise.

### `user_exists(username)`

Checks if a user with the given username already exists in the database.

- **Parameters**:
  - `username` (str): The username to check.
- **Returns**: `True` if the user exists, `False` otherwise.

### `verify_user(username, password)`

Verifies a user's credentials.

- **Parameters**:
  - `username` (str): The username of the user.
  - `password` (str): The password of the user.
- **Returns**: `True` if the credentials are correct, `False` otherwise.

### `update_user_stats(username, win)`

Updates the statistics of a user after a game.

- **Parameters**:
  - `username` (str): The username of the user.
  - `win` (bool): Indicates whether the user won (`True`) or lost (`False`) the game.
- **Modifies**: Updates the `won`, `lost`, and `game_played` counters for the user.

## Usage

Ensure that the SQLite database is set up with the appropriate schema before using these functions. These functions are designed to be used by other components of the application, such as user authentication and game logic modules.
