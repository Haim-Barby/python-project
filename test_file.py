import unittest
from unittest.mock import patch
from new_game import SpinningGame

class TestSpinningGame(unittest.TestCase):
    def setUp(self):
        self.game = SpinningGame([], {})
        self.game.x = 3#set the board
        self.game.board = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        
    @patch('builtins.input', return_value='1')
    #about patch: because in the original code we are waiting for input
    # does it patch my input every time if I use it before every function.
    def test_clockwise_90(self, mock_input):
        """right 90 degrees"""
        self.game.Rotate_clockwise()
        
        expected_board = [
            [7, 4, 1],
            [8, 5, 2],
            [9, 6, 3]
        ]
        # check ==
        self.assertEqual(self.game.board, expected_board)

    @patch('builtins.input', return_value='2') # patch 2
    def test_clockwise_180(self, mock_input):
        """180 degrees"""
        self.game.Rotate_clockwise()
        
        expected_board = [
            [9, 8, 7],
            [6, 5, 4],
            [3, 2, 1]
        ]
        self.assertEqual(self.game.board, expected_board)

    @patch('builtins.input', return_value='4') # patch 4
    def test_clockwise_360(self, mock_input):
        """check if start=end"""
        self.game.Rotate_clockwise()
        
        expected_board = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        self.assertEqual(self.game.board, expected_board)

    # other side

    @patch('builtins.input', return_value='1') # patch 1
    def test_counter_clockwise_90(self, mock_input):
        """left 90 degrees"""
        self.game.Rotate_CounterClockwise()
        
        expected_board = [
            [3, 6, 9],
            [2, 5, 8],
            [1, 4, 7]
        ]
        self.assertEqual(self.game.board, expected_board)

    @patch('builtins.input', return_value='3') #patch 3
    def test_counter_clockwise_270(self, mock_input):
        """right 90 degrees= left 270 degrees"""
        self.game.Rotate_CounterClockwise()
        
        expected_board = [
            [7, 4, 1],
            [8, 5, 2],
            [9, 6, 3]
        ]
        self.assertEqual(self.game.board, expected_board)

if __name__ == '__main__':
    unittest.main()
#It showed 'ohh you didn't do nothing...' because in option 4, the game prints it."