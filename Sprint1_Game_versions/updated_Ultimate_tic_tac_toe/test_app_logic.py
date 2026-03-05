import unittest
from unittest.mock import patch
from game_logic import UltimateTicTacToe


class TestUltimateTicTacToe(unittest.TestCase):
    @patch('game_store.store_game')
    def test_start_game(self, mock_store_game):
        game = UltimateTicTacToe()
        username = "test_user"
        game.start_game(username)

        self.assertEqual(game.username, username)
        self.assertIsNotNone(game.game_id)
        self.assertEqual(game.current_player, 'X')
        self.assertIsNone(game.last_move)
        self.assertIsNone(game.next_eligible_mini_board)
        self.assertEqual(game.mini_board_winners, [""] * 9)
        mock_store_game.assert_called_once_with(game.game_id, username, 4040, None)

    def test_restart_game(self):
        game = UltimateTicTacToe()
        game.username = "test_user"
        game.restart_game()

        self.assertIsNone(game.game_id)
        self.assertEqual(game.current_player, 'X')
        self.assertIsNone(game.last_move)
        self.assertIsNone(game.next_eligible_mini_board)
        self.assertEqual(game.mini_board_winners, [""] * 9)

    def test_check_mini_board_winner(self):
        game = UltimateTicTacToe()
        game.boards[0] = ['X', 'X', 'X', '', '', '', '', '', '']
        game.boards[1] = ['O', '', '', 'O', '', '', 'O', '', '']
        game.boards[2] = ['O', '', '', '', 'O', '', '', '', 'O']
        game.boards[3] = ['O', '', '', '', '', 'O', '', '', '']
        game.boards[4] = ['', 'O', '', '', '', 'O', '', '', '']
        game.boards[5] = ['', '', 'O', '', '', 'O', '', '', '']
        game.boards[6] = ['O', '', '', '', '', '', 'O', '', '']
        game.boards[7] = ['', '', 'O', '', '', '', '', 'O', '']
        game.boards[8] = ['O', '', '', '', '', '', '', '', 'O']

        self.assertEqual(game.check_mini_board_winner(0), 'X')
        self.assertEqual(game.check_mini_board_winner(1), 'O')
        self.assertEqual(game.check_mini_board_winner(2), 'O')
        self.assertEqual(game.check_mini_board_winner(3), 'O')
        self.assertEqual(game.check_mini_board_winner(4), 'O')
        self.assertEqual(game.check_mini_board_winner(5), 'O')
        self.assertEqual(game.check_mini_board_winner(6), 'O')
        self.assertEqual(game.check_mini_board_winner(7), 'O')
        self.assertEqual(game.check_mini_board_winner(8), 'O')
        self.assertIsNone(game.check_mini_board_winner(9))

    def test_check_overall_winner(self):
        game = UltimateTicTacToe()
        game.mini_board_winners = ['X', 'O', 'X', 'O', 'O', 'X', 'X', 'X', 'O']
        self.assertEqual(game.check_overall_winner(), 'X')

        game.mini_board_winners = ['O', 'O', 'O', 'X', 'X', 'O', 'O', 'O', 'X']
        self.assertEqual(game.check_overall_winner(), 'O')

        game.mini_board_winners = ['X', 'O', 'X', 'X', 'O', 'O', 'O', 'X', 'O']
        self.assertIsNone(game.check_overall_winner())

    def test_make_move_valid(self):
        game = UltimateTicTacToe()
        game.current_player = 'X'
        game.next_eligible_mini_board = None
        result = game.make_move(0, 0)
        self.assertTrue(result['success'])
        self.assertEqual(result['currentPlayer'], 'O')

    def test_make_move_invalid_board(self):
        game = UltimateTicTacToe()
        game.current_player = 'X'
        game.next_eligible_mini_board = 1
        result = game.make_move(0, 0)
        self.assertFalse(result['success'])

    def test_make_move_invalid_cell(self):
        game = UltimateTicTacToe()
        game.current_player = 'X'
        game.boards[0][0] = 'X'
        result = game.make_move(0, 0)
        self.assertFalse(result['success'])


if __name__ == '__main__':
    unittest.main()
