"""Deterministic tests for movement, special rolls and the terminal interface."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import call, patch

import game


class GameTests(unittest.TestCase):
    def setUp(self):
        self.players = {"Red": 0, "Blue": 0, "Green": 0}
        self.output = io.StringIO()
        quiet = redirect_stdout(self.output)
        quiet.__enter__()
        self.addCleanup(quiet.__exit__, None, None, None)

    def test_exact_finish(self):
        self.players["Red"] = 98
        with patch("game.randint", side_effect=[2]):
            self.assertEqual(game.play_game(self.players, manual=False), "Red")
        self.assertEqual(self.players["Red"], 100)

    def test_overshoot_passes_the_turn(self):
        self.players.update(Red=98, Blue=97)
        with patch("game.randint", side_effect=[4, 3]):
            self.assertEqual(game.play_game(self.players, manual=False), "Blue")
        self.assertEqual(self.players["Red"], 98)

    def test_snakes_and_ladders(self):
        for square, destination in {25: 6, 99: 56, 8: 43, 66: 92}.items():
            with self.subTest(square=square), patch("game.randint", side_effect=[2]):
                self.players["Red"] = square - 2
                self.assertEqual(game.take_turn(self.players, "Red"), 1)
                self.assertEqual(self.players["Red"], destination)

    def test_ladder_base_does_not_trigger_a_surprise(self):
        self.players["Red"] = 6
        with patch("game.SURPRISES", {8}), patch("game.randint", side_effect=[2]):
            self.assertEqual(game.take_turn(self.players, "Red"), 1)
        self.assertEqual(self.players["Red"], 43)

    def test_surprise_after_climbing(self):
        self.players["Red"] = 6
        with patch("game.SURPRISES", {43}), patch("game.randint", side_effect=[2, 0]):
            self.assertEqual(game.take_turn(self.players, "Red"), 0)
        self.assertEqual(self.players["Red"], 43)

    def test_bonus_keeps_the_move_and_same_player(self):
        self.players["Red"] = 87
        with patch("game.randint", side_effect=[2, 0, 6, 1, 1, 5]) as dice:
            self.assertEqual(game.play_game(self.players, manual=False), "Red")
        self.assertEqual(self.players, {"Red": 100, "Blue": 1, "Green": 1})
        self.assertEqual(dice.call_args_list[:3], [call(1, 6), call(0, 2), call(1, 6)])

    def test_skip_in_three_player_game(self):
        self.players["Green"] = 98
        with patch("game.randint", side_effect=[5, 1, 2]):
            self.assertEqual(game.play_game(self.players, manual=False), "Green")
        self.assertEqual(self.players, {"Red": 5, "Blue": 0, "Green": 100})

    def test_penalty_excludes_current_player_and_stops_at_zero(self):
        self.players.update(Blue=3, Green=20)
        with patch("game.randint", side_effect=[5, 2]):
            self.assertEqual(game.take_turn(self.players, "Red"), 1)
        self.assertEqual(self.players, {"Red": 5, "Blue": 0, "Green": 15})

    def test_penalty_ignores_snakes_ladders_and_surprises(self):
        self.players.update(Blue=30, Green=13, White=10)
        with patch("game.randint", side_effect=[5, 2]):
            game.take_turn(self.players, "Red")
        self.assertEqual(list(self.players.values()), [5, 25, 8, 5])

    def test_manual_invalid_input_and_quit(self):
        players = {"Red": 0, "Blue": 0}
        with patch("builtins.input", side_effect=["oops", " ROLL ", "quit"]), \
                patch("game.randint", side_effect=[3]) as dice:
            self.assertIsNone(game.play_game(players, manual=True))
            dice.assert_called_once_with(1, 6)
        self.assertEqual(players, {"Red": 3, "Blue": 0})

    def test_bonus_waits_for_a_manual_command(self):
        players = {"Red": 0, "Blue": 0}
        with patch("builtins.input", side_effect=["roll", "quit"]) as prompt, \
                patch("game.randint", side_effect=[5, 0]):
            game.play_game(players, manual=True)
        self.assertEqual(prompt.call_args_list, [call("Red [roll/quit] > ")] * 2)

    def test_player_count_selects_mode(self):
        for count in range(1, 5):
            with self.subTest(count=count), patch("game.play_game") as play, \
                    patch("builtins.input", side_effect=["", "five", "0", "5", str(count)]):
                game.main()
                play.assert_called_once_with(
                    dict.fromkeys(game.COLOURS[:count], 0), manual=count == 2
                )


if __name__ == "__main__":
    unittest.main()
