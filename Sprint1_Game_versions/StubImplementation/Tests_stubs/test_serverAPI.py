import unittest
from http.server import HTTPServer
from stub_serverAPI import ServerAPI
from threading import Thread
import http.client
import json

def run_server():
    server_address = ('localhost', 8080)
    httpd = HTTPServer(server_address, ServerAPI)
    httpd.serve_forever()

class TestServerAPI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server_thread = Thread(target=run_server)
        cls.server_thread.daemon = True
        cls.server_thread.start()

    def setUp(self):
        self.conn = http.client.HTTPConnection('localhost', 8080)

    def tearDown(self):
        self.conn.close()

    def test_registration(self):
        self.conn.request('POST', '/registration', json.dumps({'username': 'newuser', 'password': 'newpass'}))
        response = self.conn.getresponse()
        self.assertEqual(response.status, 200)

    def test_add_player_to_game(self):
        self.conn.request('POST', '/addplayer', json.dumps({'player_id': 1, 'game_id': 1}))
        response = self.conn.getresponse()
        self.assertEqual(response.status, 200)

    def test_start_new_game(self):
        self.conn.request('POST', '/startgame', json.dumps({}))
        response = self.conn.getresponse()
        self.assertEqual(response.status, 200)

    def test_make_move(self):
        self.conn.request('POST', '/makemove', json.dumps({'game_id': 1, 'player_id': 1, 'move': 'A1'}))
        response = self.conn.getresponse()
        self.assertEqual(response.status, 200)

    def test_check_move(self):
        self.conn.request('GET', '/checkmove?game_id=1')
        response = self.conn.getresponse()
        self.assertEqual(response.status, 200)

    def test_check_game_end(self):
        self.conn.request('GET', '/gameend?game_id=1')
        response = self.conn.getresponse()
        self.assertEqual(response.status, 200)

if __name__ == '__main__':
    unittest.main()
