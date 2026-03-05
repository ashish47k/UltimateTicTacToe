import unittest
from stub_HTMLModule import HTMLModule


class TestHTMLModule(unittest.TestCase):
    def setUp(self):
        self.html_module = HTMLModule()

    def test_render_game_board(self):
        game_state = {"state": "example"}
        result = self.html_module.render_game_board(game_state)
        self.assertIn("<div>Game Board HTML here</div>", result, "Game board HTML should be present in the output")

    def test_player_registration_form(self):
        result = self.html_module.player_registration_form()
        self.assertIn("<form>Registration Form HTML here</form>", result,
                      'Registration form HTML should be present in the output')

    def test_game_history(self):
        player_id = 123
        result = self.html_module.game_history(player_id)
        self.assertIn("<div>Game History HTML here</div>", result, "Game history HTML should be present in the output")

    def test_game_results(self):
        winner = "Alice"
        loser = "Bob"
        result = self.html_module.game_results(winner, loser)
        self.assertIn(f"<div>{winner} won against {loser}!</div>", result,
                      "Game results HTML should be present in the output")

    def test_player_profile(self):
        player_id = 456
        result = self.html_module.player_profile(player_id)
        self.assertIn(f"<div>Player Profile for Player ID {player_id}</div>", result,
                      "Player profile HTML should be present in the output")

    def test_error_page(self):
        error_message = "Error: Page not found"
        result = self.html_module.error_page(error_message)
        self.assertIn(f"<div>Error: {error_message}</div>", result,
                      "Error page HTML should be present in the output")


if __name__ == '__main__':
    unittest.main()
