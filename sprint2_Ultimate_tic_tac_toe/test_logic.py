import unittest
from unittest.mock import patch
from game_store import update_player1_moves, update_player2_moves
from game_logic import UltimateTicTacToe


class TestUltimateTicTacToe(unittest.TestCase):
    def setUp(self):
        self.game = UltimateTicTacToe()
        self.game.start_game("test_user")

    def test_start_game(self):
        self.assertEqual(self.game.username, "test_user")
        self.assertEqual(self.game.current_player, 'X')
        self.assertIsNone(self.game.last_move)
        self.assertIsNone(self.game.next_eligible_mini_board)
        self.assertEqual(self.game.mini_board_winners, [""] * 9)

    def test_restart_game(self):
        self.game.make_move(0, 0, 1)  # Make a move to ensure the game state changes
        self.game.restart_game()
        self.assertEqual(self.game.username, "test_user")
        self.assertEqual(self.game.current_player, 'X')
        self.assertIsNone(self.game.last_move)
        self.assertIsNone(self.game.next_eligible_mini_board)
        self.assertEqual(self.game.mini_board_winners, [""] * 9)
        # Ensure the board is reset
        self.assertEqual(self.game.boards, [["" for _ in range(9)] for _ in range(9)])

    def test_check_mini_board_winner(self):
        self.game.boards[0] = ['X', 'X', 'X', '', '', '', '', '', '']
        self.assertEqual(self.game.check_mini_board_winner(0), 'X')

    def test_check_overall_winner(self):
        self.game.mini_board_winners = ['X', '', '', '', 'X', '', '', '', 'X']
        self.assertEqual(self.game.check_overall_winner(), 'X')

    def test_check_for_draw(self):
        self.game.boards = [['X', 'O', 'X', 'O', 'X', 'O', 'O', 'X', 'O'] for _ in range(9)]
        self.assertTrue(self.game.check_for_draw())

    @patch('your_module.update_player1_moves')
    @patch('your_module.update_player2_moves')
    def test_make_move(self, mock_update_player2_moves, mock_update_player1_moves):
        result = self.game.make_move(0, 0, 1)
        self.assertTrue(result['success'])
        self.assertEqual(result['currentPlayer'], 'O')
        self.assertEqual(result['boards'][0][0], 'X')
        self.assertEqual(result['miniBoardWinners'][0], 'X')
        mock_update_player1_moves.assert_called_once_with(1, [[0, 0]])


if __name__ == '__main__':
    unittest.main()
