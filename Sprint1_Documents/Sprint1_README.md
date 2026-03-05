# Online Ultimate Tic-Tac-Toe Game Project

Welcome to our Online Ultimate Tic-Tac-Toe Game Project! It consists of a server-side Python script, a database management script using SQLite3, the game logic implemented in Python, and frontend files including HTML and JavaScript.

## Features

- Play tic-tac-toe against other players online. (not implemented yet)
- Registration and login system to keep track of player statistics.
- Real-time gameplay with interactive user interface.
- Game statistics tracking including wins, losses, and draws.

## Our Plan:
- As we do not have previous knowledge about html and javascript, it was tough for us to implement a working online game.
- We spent the first week thinking about how can we implement the game logic and how to get the cell index from the game board.
- We decided to first implement a basic tic-tac-toe game. We used some previous knowledge from challenge 8 and 9 to for the basic game. The game is under "basic tic tac toe" directory.
- Then we moved to implementing more complex tasks, like updating player won lost numnbers; before letting a player log-in, it makes sure that the player is already registered.


## Project Structure

### 1. `server.py`

This file contains the server-side code written in Python using the Bottle framework. It handles routing, serves HTML and static files, and manages WebSocket connections for real-time gameplay.

### 2. `database.py`

This script is responsible for managing the SQLite3 database. It handles player registration, login, and updates player statistics after each game.

### 3. `game_logic.py`

The game logic is implemented in this Python script. It contains functions to check for a winning condition, validate moves, and determine the game outcome.

### 4. `static` Folder

Contains static files including CSS stylesheets and JavaScript files for the frontend.

### 5. `tpl_files` Folder

Contains HTML templates used to render web pages served by the server.

## Diagrams and Charts:
- All the diagrams are under "Ultimate_tic_tac_toe" folder, this folder contains "Sprint_UML/Welcome_page_UML.png" and  "Sprint_UML/Sprint1_flowChart.png".
- These diagrams and charts will give you an idea about out project process. 
- The process model and the descriptions for each component are under "Sprint1_Description" folder.
- We have made different directories for team member reviews (TeamMateReviews) and attributions for Sprint1 (Sprint1_Attributions). 
- We already reviewed our final code which was under Ashish_ultimate_tic_tac_toe branch on March 14 th. THe code review is under MeetingNotes directory.
- Unfortunately we could not implement some feature that was required for this sprint. We added those tasks into our TeamL project kanban board backlog column. 
- THe link for kanban board: https://github.com/orgs/CS2005W24/projects/13/views/1 






## Folders and Directories: 
- Please have a look at the code under "basic tic tac toe" directory which contains the basic 3*3 grid game.
- "Ultimate_tic_tac_toe" directory contains the complete game.  
- You can also have a look at the code under " updated_Ultimate_tic_tac_toe" folder which 
  has the updated version of data storage script and user information script. 
  It also has two unit test for game_logic.py and game_store.py