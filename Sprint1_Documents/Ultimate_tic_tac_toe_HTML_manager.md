# HTML Manager Architecture Documentation

# Prepared by Naosheen Kabir

## Overview

The HtmlManager class in this file serves as a central component for managing HTML templates within a web application. This documentation outlines the purpose of the file and the functionalities provided by the HtmlManager class.

# Purpose
The purpose of the HtmlManager class is to streamline the handling of HTML template files within a web application. It simplifies the process of reading and serving various HTML templates, such as login, register, and game board templates. By centralizing these operations in one class, the codebase becomes more organized and maintainable.

# File Structure
HtmlManager Class:
- __init__(): Initializes the HtmlManager class with paths to different template files.

1. **read_template(tpl_path: str)**: Reads the content of a template file.

2. **serve_login_template()**: Serves the content of the login template.
3. **serve_register_template()**: Serves the content of the register template.
4. **serve_game_board_template()**: Serves the content of the game board template.

# Class Attributes
1. **login_tpl_path:** Path to the login template file.
register_tpl_path: Path to the register template file.

2. **game_board_tpl_path:** Path to the game board template file.

# Class Methods
1. **read_template(tpl_path: str):** Reads the content of a specified template file.
2. **serve_login_template():** Serves the content of the login template.
3. **serve_register_template():** Serves the content of the register template.
4. **serve_game_board_template():** Serves the content of the game board template.

# Conclusion
The HtmlManager class simplifies the management of HTML templates within a web application by providing methods for reading and serving template files. It enhances code organization and maintainability by centralizing template-related operations in one class.
