import unittest
import sqlite3
from game_store import connect_to_database, register_player, load_player, update_won, update_lost, update_played


class TestPlayerDatabase(unittest.TestCase):
    def setUp(self):
        # Connect to an in-memory database for testing
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()

        # Create a players table
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS players (
                                player_id INTEGER PRIMARY KEY,
                                username TEXT,
                                password TEXT,
                                game_played INTEGER,
                                won INTEGER,
                                lost INTEGER
                            )""")

    def test_register_player(self):
        # Register a new player
        register_player('test_user', 'test_password')

        # Check if the player is registered
        self.cursor.execute("SELECT * FROM players WHERE username='test_user'")
        player_data = self.cursor.fetchone()

        self.assertIsNotNone(player_data)
        self.assertEqual(player_data[1], 'test_user')  # Check if username is correct
        self.assertEqual(player_data[3], 0)  # Check if game_played is initialized to 0
        self.assertEqual(player_data[4], 0)  # Check if won is initialized to 0
        self.assertEqual(player_data[5], 0)  # Check if lost is initialized to 0

    def test_load_player(self):
        # Register a new player
        register_player('test_user', 'test_password')

        # Load the registered player
        loaded_player = load_player('test_user')

        self.assertIsNotNone(loaded_player)
        self.assertEqual(loaded_player['username'], 'test_user')
        self.assertEqual(loaded_player['password'], 'test_password')
        self.assertEqual(loaded_player['game_played'], 0)
        self.assertEqual(loaded_player['won'], 0)
        self.assertEqual(loaded_player['lost'], 0)

    def test_update_won(self):
        # Register a new player
        register_player('test_user', 'test_password')

        # Update won count for the player
        update_won('test_user')

        # Load the player to check if won count is updated
        loaded_player = load_player('test_user')

        self.assertIsNotNone(loaded_player)
        self.assertEqual(loaded_player['won'], 1)

    def test_update_lost(self):
        # Register a new player
        register_player('test_user', 'test_password')

        # Update lost count for the player
        update_lost('test_user')

        # Load the player to check if lost count is updated
        loaded_player = load_player('test_user')

        self.assertIsNotNone(loaded_player)
        self.assertEqual(loaded_player['lost'], 1)

    def test_update_played(self):
        # Register a new player
        register_player('test_user', 'test_password')

        # Update game played count for the player
        update_played('test_user')

        # Load the player to check if game played count is updated
        loaded_player = load_player('test_user')

        self.assertIsNotNone(loaded_player)
        self.assertEqual(loaded_player['game_played'], 1)

    def tearDown(self):
        # Close the connection
        self.conn.close()


if __name__ == '__main__':
    unittest.main()
