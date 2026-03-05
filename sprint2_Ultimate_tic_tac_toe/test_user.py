import unittest
from unittest.mock import patch
from user_info import User  # Replace 'your_module_name' with the actual module name where User class is defined


class TestUser(unittest.TestCase):
    def test_new_player_success(self):
        with patch('user_info.register_user', return_value=True):
            success, message = User.new_player("testuser", "testpassword")
            self.assertTrue(success)
            self.assertEqual(message, "User successfully registered.")

    def test_new_player_empty_username(self):
        success, message = User.new_player("", "testpassword")
        self.assertFalse(success)
        self.assertEqual(message, "Username or password cannot be empty.")

    def test_new_player_empty_password(self):
        success, message = User.new_player("testuser", "")
        self.assertFalse(success)
        self.assertEqual(message, "Username or password cannot be empty.")

    def test_new_player_existing_username(self):
        with patch('user_info.user_exists', return_value=True):
            success, message = User.new_player("existinguser", "testpassword")
            self.assertFalse(success)
            self.assertEqual(message, "Username already exists.")

    def test_authenticate_user_success(self):
        with patch('user_info.verify_user', return_value=True):
            success, message = User.authenticate_user("testuser", "testpassword")
            self.assertTrue(success)
            self.assertEqual(message, "User successfully logged in.")

    def test_authenticate_user_empty_username(self):
        success, message = User.authenticate_user("", "testpassword")
        self.assertFalse(success)
        self.assertEqual(message, "Username or password cannot be empty.")

    def test_authenticate_user_empty_password(self):
        success, message = User.authenticate_user("testuser", "")
        self.assertFalse(success)
        self.assertEqual(message, "Username or password cannot be empty.")

    def test_authenticate_user_invalid_credentials(self):
        with patch('user_info.verify_user', return_value=False):
            success, message = User.authenticate_user("testuser", "wrongpassword")
            self.assertFalse(success)
            self.assertEqual(message, "Username or password is incorrect.")

    # Add more test cases as needed for edge cases and error handling


if __name__ == '__main__':
    unittest.main()
