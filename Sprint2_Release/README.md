# Sprint 2 Release Notes - Online Ultimate Tic Tac Toe Game by TeamL (MUN, COMP 2005, Winter 2024)

## Ultimate Tic-Tac-Toe Project Architecture

## Table of Contents

1. [Introduction](#1-introduction)
2. [Architectural Overview](#2-architectural-overview)
3. [Components](#3-components)
    - [User Info Component](#user-info-component)
    - [Game Logic Component](#game-logic-component)
    - [JavaScript Functionality](#javascript-functionality)
    - [Game Storage Component](#game-storage-component)
    - [Server API Component](#server-api-component)
    - [HTML Manager Component](#html-manager-component)
4. [Interaction Between Components](#4-interaction-between-components)
5. [Conclusion](#5-conclusion)

---

## 1. Introduction

Welcome to the Ultimate Tic-Tac-Toe project! This user manual provides an overview of the project's architecture, including its various components and how they interact to deliver the functionality of the game. In this sprint, our team focused on enhancing the functionality of our online Ultimate Tic Tac Toe game. We have implemented login and register functionality, allowing players to register their accounts and log in to start playing the game. Additionally, we have made progress towards enabling gameplay between two players and have started saving players moves in the specified format. Furthermore, we have decided to prioritize the implementation of the undo functionality as proposed in user stories by Naosheen.

## overview
### Features Implemented
1. **Login Functionality**: Players can now log in using their registered credentials to access the game.
2. **Registration**: New players can register their accounts, and their information is stored in the `user_info.db` database.
3. **Player 1 Moves Saving**: Player 1 moves are now saved in the format `boxindex:cell index`, enabling us to track the progress of the game.
4. **Undo Functionality (Work in Progress)**: We have started working on implementing the undo functionality, which will allow players to undo their moves during gameplay.

### Known Issues
- **Gameplay Limited to Single Player**: Currently, the game only supports gameplay for a single player. We are actively working on enabling gameplay between two players in future sprints.
- **Limited Error Handling**: The error handling in the system is still limited. We are planning to enhance error handling to provide better feedback to users and improve system robustness in upcoming releases.

### Future Plans for Incomplete tasks
our focus will be on completing the following tasks:
1. **Implementing Gameplay Between Two Players**: We will prioritize enabling gameplay between two players to enhance the gaming experience.
2. **Completing Undo Functionality**: We will finalize the implementation of the undo functionality to allow players to undo their moves during gameplay.
3. **Enhancing Error Handling**: We plan to implement comprehensive error handling to improve system robustness and provide better feedback to users.
4. **Testing and Bug Fixes**: We will conduct thorough testing to identify and fix any bugs or issues in the system.


## 2. Architectural Overview

The Ultimate Tic-Tac-Toe project follows a modular architecture, with distinct components responsible for different aspects of the game. These components are designed to be loosely coupled and highly cohesive, promoting ease of maintenance and scalability.

## 3. Components

### User Info Component

The User Info component handles user registration, authentication, and statistics tracking. It interacts with the database to store user information and updates user stats based on game outcomes.

### Game Logic Component

The Game Logic component manages the state of the game, enforces game rules, and handles player interactions. It determines game outcomes, such as wins, losses, or draws, and updates the game state accordingly.

### JavaScript Functionality

The JavaScript Functionality component provides the interactive user interface for the game. It handles user inputs, such as clicks on game cells, and communicates with the server API to update the game state.

### Game Storage Component

The Game Storage component is responsible for persisting game data, including player information, game states, and statistics. It interacts with the database to store and retrieve game-related data.

### Server API Component

The Server API component serves as the intermediary between the client-side interface and the backend logic. It handles HTTP requests from the client, such as user authentication, game moves, and session management.

### HTML Manager Component

The HTML Manager component manages the serving of HTML templates for different pages of the web application, such as the login page, registration page, and game board page. It serves static files and renders dynamic content based on user interactions.

## 4. Interaction Between Components
The components of the Ultimate Tic-Tac-Toe project interact in a cohesive manner to deliver the game functionality:
- User interactions on the client-side interface trigger JavaScript functions, which communicate with the Server API component via HTTP requests.
- The Server API component processes incoming requests, interacts with the Game Logic component to update the game state, and communicates with the Game Storage component to persist game data.
- The Game Logic component determines game outcomes based on player moves and updates the game state accordingly.
- The User Info component handles user authentication, registration, and statistics tracking, interacting with the Game Storage component to store and retrieve user data.

## 5. Conclusion for the game architecture
The Ultimate Tic-Tac-Toe project architecture is designed to provide a scalable, maintainable, and interactive gaming experience. By following best practices in software engineering and modular design principles, the project offers a robust foundation for further development and enhancements.

-----------------------------------------------------------------
# Demo of the game: 
## 1. Game link :
Run the serverAPI.py from Sprint2_Ultimate_tic_tac_toe folder. It will give you a link like the one shown in the picture below. click on that link for the login page. 


![alt text](<game page link.png>)

## 2. Login:
When you are in the login page. You have to enter your username and password. if you provide a wrong username or password it will show error message. 

![alt text](<login error.png>)

## 3. Register:
If you are a new player, register for our amazing ultimate tic tac toe game! The username can only be a text and the password has to be a int value. 

![alt text](registration.png)

## 4. Game page: 
After successful registration for our amazing game, you will get a popup message saying "Player has successflly registered" click on "ok" and you will be redirected to the game page. Which will like like this: 

![alt text](<game page.png>)

## 5. Restart game button and Link for game rules: 
At some point you may not be happy with your current game and you might realize that the moves you have made were big mistakes. That is why we have added the "Restart Game" button at the top left corner of the game page. A link to the game rules has also been added. 

## 7. Pop up messages for invalid moves:
Ultimate tic tac toe is not as easy as the basic 3*3 grid tic tac toe. When a player wants to take a move in a cell which is not accessible according to the game rules, It will show that the move is not valid.  

![alt text](<invalid moves.png>)


----------------------------------------------------------------------
This user manual provides an overview of the Ultimate Tic-Tac-Toe project architecture, explaining the roles and interactions of its various components. For more detailed information on each component, please refer to the respective architectural documents.
