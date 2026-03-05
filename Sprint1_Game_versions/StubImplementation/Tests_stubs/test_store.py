import unittest
import sqlite3
from applogic import Game
from stub_user import Player
from stub_store import create_table, load_game, load_player, update_won, update_lost, update_played, move, register_player, store_game, remove_player, delete_game

class TestDatabaseMethods(unittest.TestCase):

    def test_create_table(self):
        create_table()
        conn = sqlite3.connect('game_database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        self.assertIn(('players',), tables)
        self.assertIn(('games',), tables)

    def test_load_game(self):
        game = Game(1)
        load_game(game)
        self.assertEqual(game.game_info, ["Not implemented"])

    def test_load_player(self):
        player = Player(1)
        load_player(player)
        self.assertEqual(player.player_info, ["Not Implemented"])


    def test_update_won(self):
        player = Player(1)
        result = update_won(player)
        self.assertEqual(result, 0)

    def test_update_lost(self):
        player = Player(1)
        result = update_lost(player)
        self.assertEqual(result, 0)

    def test_update_played(self):
        player = Player(1)
        result = update_played(player)
        self.assertEqual(result, 0)

    def test_move(self):
        game = Game(1)
        player_id = 1
        index = 1
        result = move(game, player_id, index)
        self.assertEqual(result, index)

    def test_register_player(self):
        player_id = 1
        password = "password"
        result = register_player(player_id, 123)
        self.assertEqual(result, player_id)

    def test_store_game(self):
        game_id = 1
        player1_id = 1
        player2_id = 2
        result = store_game(game_id, player1_id, player2_id)
        self.assertEqual(result, game_id)

    def test_remove_player(self):
        player_id = 1
        result = remove_player(player_id)
        self.assertEqual(result, player_id)

    def test_delete_game(self):
        game_id = 1
        result = delete_game(game_id)
        self.assertEqual(result, game_id)


if __name__ == '__main__':
    unittest.main()
