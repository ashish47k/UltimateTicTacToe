import unittest
import sqlite3
from game_store import register_user, user_exists, verify_user, update_user_stats, insert_new_game, update_player1_moves, update_player2_moves, get_game_by_id

class TestGameStoreFunctions(unittest.TestCase):

    def setUp(self):
        # Connect to the game database
        self.conn = sqlite3.connect('sprint2_Ultimate_tic_tac_toe/user_info.db')
        self.cursor = self.conn.cursor()

    def tearDown(self):
        # Close the database connection
        self.conn.close()

    def test_register_user(self):
        # Test user registration
        self.assertTrue(register_user('test_user', 'test_password'))

    def test_user_exists(self):
        # Test user existence check
        register_user('test_user', 'test_password')
        self.assertTrue(user_exists('test_user'))
        self.assertFalse(user_exists('nonexistent_user'))

    def test_verify_user(self):
        # Test user verification
        register_user('test_user', 'test_password')
        self.assertTrue(verify_user('test_user', 'test_password'))
        self.assertFalse(verify_user('test_user', 'wrong_password'))

    def test_update_user_stats(self):
        # Test updating user statistics
        register_user('test_user', 'test_password')
        update_user_stats('test_user', win=1, draw=0)
        self.cursor.execute("SELECT won, lost FROM players WHERE username = 'test_user'")
        user_stats = self.cursor.fetchone()
        self.assertEqual(user_stats, (1, 0))

    def test_insert_new_game(self):
        # Test inserting a new game
        game_id = insert_new_game(1, 2)
        self.assertIsNotNone(game_id)

    def test_update_player1_moves(self):
        # Test updating player 1 moves
        game_id = insert_new_game(1, 2)
        update_player1_moves(game_id, [(0, 0)])
        self.cursor.execute("SELECT player1_moves FROM games WHERE game_id = ?", (game_id,))
        game = self.cursor.fetchone()
        self.assertEqual(game[0], '0:0')

    def test_update_player2_moves(self):
        # Test updating player 2 moves
        game_id = insert_new_game(1, 2)
        update_player2_moves(game_id, [(1, 1)])
        self.cursor.execute("SELECT player2_moves FROM games WHERE game_id = ?", (game_id,))
        game = self.cursor.fetchone()
        self.assertEqual(game[0], '1:1')

    def test_get_game_by_id(self):
        # Test retrieving a game by ID
        game_id = insert_new_game(1, 2)
        game = get_game_by_id(game_id)
        self.assertIsNotNone(game)
        self.assertEqual(game[0], game_id)

if __name__ == '__main__':
    unittest.main()
