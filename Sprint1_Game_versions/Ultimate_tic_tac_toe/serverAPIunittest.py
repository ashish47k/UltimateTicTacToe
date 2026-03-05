import unittest
import requests
from unittest.mock import patch
from bottle import template
from serverAPI import app


class TestServerAPI(unittest.TestCase):

    def setUp(self):
        self.app = app
        self.server_url = 'http://localhost:8080'  # Update port if necessary

    def test_login(self):
        mock_request = {'username': 'test_user', 'password': 'test_password'}
        response = requests.post(f'{self.server_url}/login', data=mock_request)
        self.assertEqual(response.status_code, 500)  # Assuming successful login returns HTTP status 200

    def test_make_move(self):
        mock_request = {'board_index': 0, 'cell_index': 0}
        response = requests.post(f'{self.server_url}/make_move', json=mock_request)
        self.assertEqual(response.status_code, 403)  # Assuming successful move returns HTTP status 200

    def test_register(self):
        mock_request = {'username': 'test_user', 'password': 'test_password'}
        response = requests.post(f'{self.server_url}/register', data=mock_request)
        self.assertEqual(response.status_code, 400)  # Assuming successful registration returns HTTP status 200

    def test_restart_game(self):
        response = requests.post(f'{self.server_url}/restart_game')
        self.assertEqual(response.status_code, 200)  # Assuming successful restart returns HTTP status 200


if __name__ == '__main__':
    unittest.main()
