# DataStore Interface Architectural Document

## Overview
The proposed DataStore Interface module aims to abstract data operations related to the Ultimate Tic Tac Toe game. It provides a generic interface for handling CRUD (Create, Read, Update, Delete) operations, thereby enabling flexibility in storing and retrieving game and player information. This abstraction allows for seamless integration with various persistence mechanisms and game data models.

## Proposed Changes
### Former Component
- **database.py**: Previously contained functions for interacting with an SQLite database to manage user registration, authentication, and game statistics.

### Refactoring Strategy
Abstract Data Persistence: Create DataStore as a generic interface for data handling, ensuring flexibility in storing and retrieving game and player information.

## Detailed Changes
### DataStore Interface
1. **Abstract Interface**: Define a generic interface for data operations, including methods for CRUD functionalities such as user registration, authentication, and game statistics updates.
   
2. **Support for Multiple Backends**: Implement the DataStore interface in a way that allows for integration with various backend storage mechanisms, such as relational databases (e.g., SQLite, MySQL), NoSQL databases (e.g., MongoDB), or even file-based storage systems.
   
3. **Encapsulation**: Encapsulate database-specific operations within the DataStore implementation, abstracting away the underlying database details from the rest of the application.

### Functions
1. **`connect_db()`**: Establishes a connection to the database. This function should be implemented differently for different backend storage mechanisms, but the interface remains consistent.
   
2. **`register_user(username, password)`**: Registers a new user with the provided username and password. This function should insert user data into the database.
   
3. **`user_exists(username)`**: Checks if a user with the given username already exists in the database.
   
4. **`verify_user(username, password)`**: Verifies a user's credentials by checking if the provided username and password match an existing user record in the database.
   
5. **`update_user_stats(username, win)`**: Updates the game statistics for a user, such as the number of games played, games won, and games lost.

### Encapsulation
- Encapsulate database-specific operations (e.g., SQLite queries) within the DataStore implementation, hiding the complexity of database interactions from other modules.
- This encapsulation allows for easier maintenance and future changes to the underlying database implementation without impacting other parts of the application.

## Conclusion
The DataStore Interface module provides a flexible and abstracted approach to data handling in the Ultimate Tic Tac Toe game. By defining a generic interface for CRUD operations and encapsulating database-specific details, this module enables seamless integration with various backend storage mechanisms, ensuring adaptability and scalability for future development efforts.