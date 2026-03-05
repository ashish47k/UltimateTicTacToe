import unittest
from unittest.mock import patch
from game_logic import UltimateTicTacToe


class TestUltimateTicTacToe(unittest.TestCase):

    def test_restart_game(self):
        game = UltimateTicTacToe()
        game.start_game("test_user")
        game.make_move(0, 0)
        game.restart_game()
        self.assertIsNone(game.last_move)
        self.assertEqual(game.current_player, 'X')
        self.assertEqual(game.next_eligible_mini_board, None)
        self.assertEqual(game.mini_board_winners, [""] * 9)

    def test_check_mini_board_winner(self):
        game = UltimateTicTacToe()
        game.boards = [
            ['X', 'X', 'X', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', ''],
            ['', '', '', '', '', '', '', '', '']
        ]
        winner = game.check_mini_board_winner(0)
        self.assertEqual(winner, 'X')

    def test_check_overall_winner(self):
        game = UltimateTicTacToe()
        game.mini_board_winners = ['X', 'X', 'X', '', '', '', '', '', '']
        winner = game.check_overall_winner()
        self.assertEqual(winner, 'X')

    @patch('game_logic.UltimateTicTacToe.check_mini_board_winner')
    def test_make_move(self, mock_check_mini_board_winner):
        game = UltimateTicTacToe()
        mock_check_mini_board_winner.return_value = None
        result = game.make_move(0, 0)
        self.assertTrue(result["success"])
        self.assertEqual(game.current_player, 'O')
        self.assertEqual(game.next_eligible_mini_board, 0)


if __name__ == '__main__':
    unittest.main()
