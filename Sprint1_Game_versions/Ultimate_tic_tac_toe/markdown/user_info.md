# User Management API Documentation

This documentation outlines the functionalities provided by the `User` class in `user_info.py`, which interacts with a database to manage user information and authentication for an application.

## Class Methods

### `new_player(username, password)`

Registers a new user with the specified username and password.

- **Parameters**:
  - `username` (string): The username of the new user.
  - `password` (string): The password for the new user.
- **Returns**: A tuple `(success, message)` where:
  - `success` (bool): Indicates whether the registration was successful.
  - `message` (string): Provides information about the outcome.

### `authenticate_user(username, password)`

Authenticates a user based on the provided username and password.

- **Parameters**:
  - `username` (string): The username of the user attempting to log in.
  - `password` (string): The password of the user.
- **Returns**: A tuple `(success, message)` where:
  - `success` (bool): Indicates whether the authentication was successful.
  - `message` (string): Provides information about the outcome.

### `update_player(username, win)`

Updates the user's statistics in the database, presumably to reflect a win or loss in a game.

- **Parameters**:
  - `username` (string): The username of the user whose statistics are to be updated.
  - `win` (bool): A boolean indicating whether the user won (`True`) or lost (`False`) a game.
- **Returns**: None.

## Database Interaction

The `User` class interacts with the application's database through the following functions, which are assumed to be defined in a `database` module:

- `register_user(username, password)`: Registers a new user.
- `user_exists(username)`: Checks if a user already exists.
- `verify_user(username, password)`: Verifies a user's login credentials.
- `update_user_stats(username, win)`: Updates a user's win/loss statistics.
