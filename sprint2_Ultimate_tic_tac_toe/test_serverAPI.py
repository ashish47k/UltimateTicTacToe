import unittest
from unittest.mock import patch
from bottle import Bottle, request, response
import serverAPI


class TestServerAPI(unittest.TestCase):

    def setUp(self):
        self.app = serverAPI.app
        self.mock_request_data = {}

    def mock_request(self):
        return self.mock_request_data

    @patch('serverAPI.request.json', new_callable=mock_request)
    def test_login(self, mock_request_json):
        mock_request_json.return_value = {'username': 'test_user', 'password': 'test_password'}
        response = self.app.post('/login')
        self.assertEqual(response.status, "500 Internal Server Error")  # Update expected status based on your app logic

    @patch('serverAPI.request.json', new_callable=mock_request)
    def test_make_move(self, mock_request_json):
        mock_request_json.return_value = {'board_index': 0, 'cell_index': 0}
        response = self.app.post('/make_move')
        self.assertEqual(response.status, "403 Forbidden")  # Update expected status based on your app logic

    @patch('serverAPI.request.forms', new_callable=mock_request)
    def test_register(self, mock_request_forms):
        mock_request_forms.return_value = {'username': 'test_user', 'password': 'test_password'}
        response = self.app.post('/register')
        self.assertEqual(response.status, "400 Bad Request")  # Update expected status based on your app logic

    def test_restart_game(self):
        response = self.app.post('/restart_game')
        self.assertEqual(response.status, "200 OK")  # Assuming successful restart


if __name__ == '__main__':
    unittest.main()
