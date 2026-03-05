# User info Architectural Document

## Table of Contents

1. [Introduction](#introduction)
2. [Architectural Overview](architectural-overview)
3. [Design Principles](#design-principles)
4. [System Components](#system-components)
5. [Interaction between Components](#interaction-between-components)
6. [Conclusion](#conclusion)

## 1. Introduction

This document provides an architectural overview of the user info component for the ultimate tic tac toe web app. The user info module is responsible for registaring the user into the database by providing a unique username and a password, or checking if said username already exists with the correct password in the case of a login. It is also responsible for updating the user's stats (wins, draws, losses).

## 2. Architectural Overview

The architecture of user info is designed with principles like modularity, high cohesion and low coupling in mind. It consists of three modules, which work together to esnure the ability for users to registar their accounts and be safe from attempts to claim their accounts.

## 3. Design Principles

### Decoupling

The user info component makes use of agreed upon design priciples for code, such as coupling. The modules in the user info component are designed in a way the minimizes dependicies from other modules, so that it would be easier to change the component without breaking everything else.

### Cohesion

The user info modules are designed in a way that ensures high cohesion, so that every module is responsible for one task and one task only so that the code is easier to understand by other programmers who might want to make use of the user info component.

### Speration of concerns

The user info component also follows the seperation of concerns principle, each module is focusing on one specific task only in regards to user info related task (like authntication and registering players).

## 4. System Components

### Storing players

The user info component makes use of the `game_store.py` component when used to register players to store them in the database, it makes use of the `user_exists()` module to check if the username is unique when registering, and it makes use of `register_player()` after the check is done, if the user doesn't exist allow the player to register else error, both of these modules are used in the `new_player()` module in the user info component.

### Authenticating players

The user info component makes use of the `game_store.py` component when used to verify the info provided by a user with the database, it makes use of the `verify_user()` module to check if the username and password match an entry in the database, if so allow login else login fails.

### Updating player stats

The user info component makes use of the `game_store.py` component when used to update a players stats when they win or draw, it makes use of the `update_user_stats()` modlue to update the user's stats.

## 5. Interaction between Components

The user info component interactes with other parts of the ultimate tic tac toe web app such as the `serverAPI.py` where it makes use of the user info component to handle registering players, logins, sessions, and updates to stats. The user info component makes use of the `game_store.py` component to store user info and stats in the database.

## 6. Conclusion

The architectural design of the user info component ensure modularity, flexability and reusability. It also adheres to the design principles of software engineering such as cohesion and coupling. It provides a basic function to facilitate the need of regisatring users and authenticating their login info, as well as updating their stats throught their games of ultimate tic tac toe.
