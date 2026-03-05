import unittest
from Stub_user_info import user_info

class Test_user_info(unittest.TestCase):

    def setUp(self):
        self.user = user_info()

    def test_new_player(self):
        example = self.user.new_player(1598, 15615)
        self.assertIn(example)

    def test_load_player(self):
        example = self.user.load_player()
        self.assertIn(example)

    def test_increment_won(self):
        example = self.user.increment_won()
        self.assertIn(example)

    def test_increment_lost(self):
        example = self.user.increment_lost()
        self.assertIn(example)

    def test_increment_played(self):
        example = self.user.increment_played()
        self.assertIn(example)

    def test_score(self):
        example = self.user.store()
        self.assertIn(example)
