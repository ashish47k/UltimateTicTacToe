# Server API Architecture Document

## Introduction

This document provides a detailed architecture of the Server API for the Ultimate Tic Tac Toe. It outlines the components, responsibilities, interactions, and technologies used to provide a server-side application.
The Server API is designed to handle multiplayer Ultimate Tic Tac Toe. It acts as an intermediary between the client application and the backend services.

## Components

- HTTP Server: Utilizes Python's http.server library to listen for and handle HTTP requests.
- Request Handler (ServerAPI): Interprets HTTP requests, routes them to appropriate handlers based on the request path, and returns the corresponding HTTP responses.
- User Information (UserInfo): Manages user data, including registration, authentication, and user profiles.
- Game Logic (GameLogic): Controls the game state, rules, player actions, and game outcomes.
- HTML Constructor (HTMLConstructor): Generates HTML content for certain responses, useful for web clients requiring server-rendered pages.

## Interactions

- HTTP Requests/Responses: Clients interact with the server via HTTP requests. The server processes these requests and responds with HTTP responses.
- User Actions: User-related actions (e.g., registration, login) are handled by the UserInfo component.
- Game Actions: Game-related actions (e.g., start game, make move) are processed by the GameLogic component.

## Data Flow

- Client sends HTTP request: A request is sent to the server, containing a specific path and, if applicable, data.
- Server parses request: The ServerAPI parses the request path and data.
- Request routing: Based on the request path, the request is routed to the appropriate handler method.
- Handler processing: The handler method processes the request, potentially interacting with UserInfo, GameLogic, or HTMLConstructor.
- Response generation: Once processing is complete, a response is generated and sent back to the client.

![serverAPI diagram](../img/serverDiagram.png)