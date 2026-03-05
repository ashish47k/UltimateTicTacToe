# Architectural Framework Proposal: Universal Game Framework (UGF)

## Objective

The aim of this document is to outline a proposed refactoring strategy for transforming the existing Ultimate Tic Tac Toe project into a Universal Game Framework (UGF) capable of supporting any turn-based two-player game. This entails a shift from a game-specific architecture to a modular, generic framework, enhancing flexibility, reusability, and ease of development for diverse game types.

## Current Structure Overview

The current project architecture is tightly coupled with the Ultimate Tic Tac Toe game, including specific game logic, player management, and data handling. The structure primarily consists of:

- **Game Logic** (`game_logic.py`): Contains rules and mechanics specific to Ultimate Tic Tac Toe.
- **Player Management** (`user_info.py`): Handles player data, tailored to the current game.
- **Data Persistence** (`database.py`): Manages game state and player information storage.
- **Server API** (`serverAPI.py`): Exposes server-side logic to the frontend.
- **Frontend Components** (`game.js`, `game_board.tpl`, `login.tpl`,`register.tpl`): Implements the user interface and interaction.

## Proposed Framework Architecture

### Core Modules

1. **GameEngine Interface**
   - **Formerly**: `game_logic.py`
   - **Change**: Abstract into a generic interface handling the game flow, turn management, and win conditions. Allows for game-specific implementations.

2. **GameState Interface**
   - **New Addition**: Defines the structure for game states, including board configurations and player statuses. Customizable for different games.

3. **Player Interface**
   - **Formerly**: Part of `user_info.py`
   - **Change**: Generalizes player attributes and actions, facilitating extensions for different player types (AI, online opponents).

4. **DataStore Interface**
   - **Formerly**: `database.py`
   - **Change**: Abstracts data operations (CRUD) to support various persistence mechanisms and game data models.

5. **GameAPI Modular Components**
   - **Formerly**: `serverAPI.py`
   - **Change**: Generalizes to provide a set of standard API endpoints for game actions, adaptable to specific games through configuration.

6. **Dynamic UI Components**
   - **Formerly**: `game.js`, `game_board.tpl`
   - **Change**: Utilizes modular and templating approaches to create adaptable UIs for different game states and interactions.

### Refactoring Strategy

1. **Abstract Game Logic**: Implement `GameEngine` as an interface with methods for initializing games, processing turns, and checking game outcomes. Game-specific logic is provided by subclasses.

2. **Modularize GameState**: Define `GameState` to encapsulate all aspects of the game's state, offering methods for state retrieval and updates, enabling diverse game designs.

3. **Generalize Player Management**: Refactor player management to use the `Player` interface, allowing for easy customization of player data and behavior.

4. **Abstract Data Persistence**: Create `DataStore` as a generic interface for data handling, ensuring flexibility in storing and retrieving game and player information.

5. **Decouple Server API**: Redesign `GameAPI` into modular components, each responsible for different aspects of game interaction, making the API adaptable to various games.

6. **Implement Dynamic UI**: Develop frontend components to dynamically adjust based on the game being played, ensuring a consistent user experience across different games.

## Utilizing the Framework

Game developers can leverage the UGF by:

- **Extending Core Interfaces**: Implement game-specific logic, states, and player management by extending the provided interfaces.
- **Configuring Data Persistence**: Customize the `DataStore` for the game's data requirements.
- **Adapting the API**: Utilize `GameAPI` modules to interface with game logic, supporting diverse client interactions.
- **Creating Game-Specific UIs**: Design UI components that respond to the game state and player actions, facilitated by the dynamic UI system.

## Conclusion

The proposed refactoring into the Universal Game Framework represents a strategic pivot towards a highly modular, flexible architecture. By abstracting core components and defining clear interfaces, UGF makes the process of developing and integrating different turn-based two-player games more streamlined and efficient, opening up vast possibilities for game designers and developers.

## Implimented FrameWork
![Implimented FrameWork](Framework.png)

## Universal Game Framework (UGF)
![RefactoringStrategy](docGameFrame_Ashish.png)