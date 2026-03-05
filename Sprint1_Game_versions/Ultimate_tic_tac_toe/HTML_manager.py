class HtmlManager:
    """
    A class for managing HTML templates.

    Attributes:
        login_tpl_path (str): Path to the login template file.
        register_tpl_path (str): Path to the register template file.
        game_board_tpl_path (str): Path to the game board template file.

    Methods:
        read_template(tpl_path: str) -> str:
            Reads the content of a template file.

        serve_login_template() -> str:
            Serves the login template content.

        serve_register_template() -> str:
            Serves the register template content.

        serve_game_board_template() -> str:
            Serves the game board template content.
    """

    def __init__(self):
        """
        Initializes the HtmlManager with template file paths.
        """
        self.login_tpl_path = "./tpl_files/login.tpl"
        self.register_tpl_path = "./tpl_files/register.tpl"
        self.game_board_tpl_path = "./tpl_files/game_board.tpl"

    def read_template(self, tpl_path: str) -> str:
        """
        Reads the content of a template file.

        Args:
            tpl_path (str): Path to the template file.

        Returns:
            str: Content of the template file, or None if file not found.
        """
        try:
            with open(tpl_path, "r") as tpl_file:
                return tpl_file.read()
        except FileNotFoundError:
            return None

    def serve_login_template(self) -> str:
        """
        Serves the login template content.

        Returns:
            str: Login template content.
        """
        return self.read_template(self.login_tpl_path)

    def serve_register_template(self) -> str:
        """
        Serves the register template content.

        Returns:
            str: Register template content.
        """
        return self.read_template(self.register_tpl_path)

    def serve_game_board_template(self) -> str:
        """
        Serves the game board template content.

        Returns:
            str: Game board template content.
        """
        return self.read_template(self.game_board_tpl_path)

# Example usage
if __name__ == "__main__":
    html_manager = HtmlManager()

    # Serve login template
    login_template = html_manager.serve_login_template()
    print("Login Template:")
    print(login_template)

    # Serve register template
    register_template = html_manager.serve_register_template()
    print("\nRegister Template:")
    print(register_template)

    # Serve game board template
    game_board_template = html_manager.serve_game_board_template()
    print("\nGame Board Template:")
    print(game_board_template)