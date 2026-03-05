import unittest
import sqlite3
import os
import database


class TestUserFunctions(unittest.TestCase):

    def setUp(self):
        # Set up a temporary database in memory for testing
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE users (
                                username TEXT PRIMARY KEY,
                                password TEXT,
                                game_played INTEGER,
                                won INTEGER,
                                lost INTEGER
                             )''')

    def tearDown(self):
        # Close the connection and clean up
        self.conn.close()

    def test_register_user(self):
        # Test registering a new user
        database.register_user('test_user', 'password123')
        self.assertTrue(database.user_exists('test_user'))

    def test_user_exists(self):
        # Test checking user existence
        self.assertFalse(database.user_exists('nonexistent_user'))
        database.register_user('existing_user', 'password456')
        self.assertTrue(database.user_exists('existing_user'))

    def test_verify_user(self):
        # Test verifying user credentials
        database.register_user('user1', 'password1')
        self.assertTrue(database.verify_user('user1', 'password1'))
        self.assertFalse(database.verify_user('user1', 'wrong_password'))

    def test_update_user_stats(self):
        # Test updating user statistics
        database.register_user('user2', 'password2')
        database.update_user_stats('user2', win=True)
        user_stats = self.cursor.execute("SELECT * FROM users WHERE username=?", ('user2',)).fetchone()
        self.assertEqual(user_stats[3], 1)  # Check won games count
        self.assertEqual(user_stats[4], 0)  # Check lost games count
        self.assertEqual(user_stats[2], 1)  # Check total games played

        database.update_user_stats('user2', win=False)
        user_stats = self.cursor.execute("SELECT * FROM users WHERE username=?", ('user2',)).fetchone()
        self.assertEqual(user_stats[3], 1)  # Check won games count remains same
        self.assertEqual(user_stats[4], 1)  # Check lost games count increments
        self.assertEqual(user_stats[2], 2)  # Check total games played increments


if __name__ == '__main__':
    unittest.main()
