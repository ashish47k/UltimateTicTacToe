# Architectural Document for Online Tic-Tac-Toe Game Storage component

## Table of Contents

1. [Introduction](#1-introduction)
2. [Architectural Overview](#2-architectural-overview)
3. [Design Principles](#3-design-principles)
   - [Decoupling](#decoupling)
   - [Cohesion](#cohesion)
   - [Separation of Concerns](#separation-of-concerns)
4. [System Components](#4-system-components)
   - [Database Layer](#database-layer)
   - [Data Access Layer](#data-access-layer)
5. [Interaction between Components](#5-interaction-between-components)
6. [Conclusion](#6-conclusion)

---

## 1. Introduction

This document provides a detailed architectural overview of the Online Tic-Tac-Toe Game storage system. The system allows players to register, play games, and keep track of their statistics. The architecture ensures modularity, scalability, and maintainability while adhering to software engineering principles.

## 2. Architectural Overview

The architecture follows a layered design pattern, comprising two main layers: Database Layer, Data Access Layer.

## 3. Design Principles

### Decoupling

Decoupling is achieved by separating components into distinct layers, allowing changes in one layer to have minimal impact on other layers. For example, the Data Access Layer isolates database interactions from the rest of the system, enabling flexibility in database implementation without affecting logic or presentation.

### Cohesion

Cohesion refers to the degree of relatedness among elements within a module. Each layer exhibits high cohesion, with components within the same layer performing closely related tasks. For instance, the game logic and user_info and game storage contains functions for player registration, game management, and statistics tracking, ensuring logical grouping of functionalities.

### Separation of Concerns

Separation of Concerns ensures that each component focuses on a specific aspect of the system's functionality. For example, the Presentation handles user interactions and interface rendering, while the Logic component  manages game rules and player statistics and the game storage directly manipulates the database. This separation simplifies development, debugging, and maintenance tasks.

## 4. System Components

### Database Layer

The Database Layer consists of SQLite, which stores player information, game data, and statistics. It provides persistent storage for the system and ensures data integrity.The database is created externally by SQLite3 shell. 

### Data Access Layer

The Data Access Layer interacts directly with the database, handling CRUD (Create, Read, Update, Delete) operations. It encapsulates database logic, shielding higher layers from database implementation details. Functions such as `connect_to_database()` and `load_player()` facilitate data retrieval and manipulation.

- `connect_to_database()`: Establishes a connection to the database.
- `register_player(username, password)`: Registers a new player in the database.
- `update_playah(username, info)`: Updates a player's information in the database.
- `load_game(game_id)`: Loads game information from the database.
- `load_player(username)`: Loads player information from the database.
- `update_won(username)`: Updates the count of won matches for a player in the database.
- `update_lost(username)`: Updates the count of lost matches for a player in the database.
- `update_played(username)`: Updates the count of matches played by a player in the database.
- `move(game_id, player_id, index)`: Stores a player's move in the game database.
- `store_game(game_id, player1_id, player2_id, winner=None)`: Stores a new game in the database.
- `remove_player(username)`: Removes a player from the database.
- `delete_game(game_id)`: Deletes a game from the database.
- `update_player1_moves(game_id, moves)`: Updates the moves of player 1 for a specific game. This function takes the game ID and a list of moves made by player 1. It retrieves the  current moves for player 1 from the database, appends the new moves, and updates the database with the updated moves.

### Game Logic and User_info

The Game Logic and user_info contains the core logic of the system, including player registration, game management, and statistical calculations. It orchestrates interactions between the Data Access Layer and game presentation Layer, enforcing game rules and updating player records accordingly.

### Presentation Layer

The Presentation Layer handles user interactions and interface rendering. It communicates with the Logic Layer to retrieve game data and works with user_info to update player statistics based on user inputs.

## 5. Interaction between Components

Interaction between components follows a top-down approach, with higher layers invoking functions from lower layers to perform tasks.

## 6. Conclusion

The architectural design of the Online Tic-Tac-Toe Game storage system ensures modularity, maintainability, and scalability. By adhering to software engineering principles such as decoupling, cohesion, and separation of concerns, the system facilitates efficient development, testing, and evolution. The layered architecture allows for easy integration of new features and modifications, enabling the system to adapt to changing requirements and scale effectively.

### Additional Notes:

#### Features Implemented:
- Player registration and authentication.
- Game management (store game data, update player statistics).
- Database interaction (CRUD operations).

#### Limitations:
- Limited error handling: The current implementation lacks comprehensive error handling for database operations and user inputs. I Am working on these. 
- Scalability concerns: As the system grows and handles more concurrent users, scalability issues may arise due to the use of SQLite as the database solution.

#### Proposed Changes for New Features:
- Implementing enhanced error handling to provide better feedback to users and improve system robustness.
- Storing player moves, new function to undo player moves. 