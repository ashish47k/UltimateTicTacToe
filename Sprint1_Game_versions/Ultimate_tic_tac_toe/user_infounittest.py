import unittest
from unittest.mock import patch
from user_info import User

class TestUser(unittest.TestCase):

    @patch('user.user_exists', return_value=False)
    @patch('user.register_user', return_value=True)
    def test_new_player_success(self, mock_register_user, mock_user_exists):
        success, message = User.new_player('test_user', 'password123')
        self.assertTrue(success)
        self.assertEqual(message, "User successfully registered.")
        mock_user_exists.assert_called_once_with('test_user')
        mock_register_user.assert_called_once_with('test_user', 'password123')

    @patch('user.user_exists', return_value=True)
    def test_new_player_username_exists(self, mock_user_exists):
        success, message = User.new_player('existing_user', 'password123')
        self.assertFalse(success)
        self.assertEqual(message, "Username already exits")
        mock_user_exists.assert_called_once_with('existing_user')

    @patch('user.verify_user', return_value=True)
    def test_authenticate_user_success(self, mock_verify_user):
        success, message = User.authenticate_user('test_user', 'password123')
        self.assertTrue(success)
        self.assertEqual(message, "User successfully login")
        mock_verify_user.assert_called_once_with('test_user', 'password123')

    @patch('user.verify_user', return_value=False)
    def test_authenticate_user_failure(self, mock_verify_user):
        success, message = User.authenticate_user('test_user', 'wrong_password')
        self.assertFalse(success)
        self.assertEqual(message, "Username or password wrong")
        mock_verify_user.assert_called_once_with('test_user', 'wrong_password')

    @patch('user.update_user_stats')
    def test_update_player(self, mock_update_user_stats):
        User.update_player('test_user', win=True)
        mock_update_user_stats.assert_called_once_with('test_user', True)

if __name__ == '__main__':
    unittest.main()
