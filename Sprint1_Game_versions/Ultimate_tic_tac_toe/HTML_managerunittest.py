import unittest
from unittest.mock import patch
from HTML_manager import HtmlManager  # Replace 'your_module' with the appropriate module name


class TestHtmlManager(unittest.TestCase):

    @patch('HTML_manager.open', create=True)
    def test_serve_login_template(self, mock_open):
        # Mocking the file read operation
        mock_open.return_value.__enter__.return_value.read.return_value = "Login Template Content"
        html_manager = HtmlManager()
        template_content = html_manager.serve_login_template()
        self.assertEqual(template_content, "Login Template Content")

    @patch('HTML_manager.open', create=True)
    def test_serve_register_template(self, mock_open):
        # Mocking the file read operation
        mock_open.return_value.__enter__.return_value.read.return_value = "Register Template Content"
        html_manager = HtmlManager()
        template_content = html_manager.serve_register_template()
        self.assertEqual(template_content, "Register Template Content")

    @patch('HTML_manager.open', create=True)
    def test_serve_game_board_template(self, mock_open):
        # Mocking the file read operation
        mock_open.return_value.__enter__.return_value.read.return_value = "Game Board Template Content"
        html_manager = HtmlManager()
        template_content = html_manager.serve_game_board_template()
        self.assertEqual(template_content, "Game Board Template Content")


if __name__ == '__main__':
    unittest.main()
