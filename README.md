# 🐍 Pythons and Ladders

Race to square 100 in a Python terminal game. Share a keyboard with a friend or watch up to four players race automatically. Five surprise squares can change who rolls next or send your opponents backwards.

## Quick start

You'll need **Python 3.10 or newer**. The game uses only the Python standard library.

1. Clone this repository or download and extract the ZIP.
2. Open a terminal in the folder containing `game.py`.
3. Run the command for your system.

**macOS or Linux**

```bash
python3 game.py
```

**Windows**

```powershell
py game.py
```

## How to play

Choose **2** to play with a friend. Red starts. When your colour appears, type `roll` and press Enter, then pass the keyboard to whoever the next prompt names. Type `quit` at any prompt during a turn to end the game.

| Players | Mode | Colours |
| --- | --- | --- |
| 1 | Automatic solo run | Red |
| 2 | Two players, one keyboard | Red, Blue |
| 3 | Automatic race | Red, Blue, Green |
| 4 | Automatic race | Red, Blue, Green, White |

### Example round

```text
Pythons and Ladders
Choose 2 to play together, or 1, 3 or 4 to watch a simulation.
Players [1-4] > 2
First to exactly 100 wins.
Red 0  |  Blue 0
Red [roll/quit] > roll
Red rolled 5 and moved from 0 to 5.
Surprise 0! Red rolls again.
Red 5  |  Blue 0
Red [roll/quit] > roll
Red rolled 3 and moved from 5 to 8.
Ladder! Climb up to 43.
Red 43  |  Blue 0
Blue [roll/quit] > quit
Game ended.
```

## Rules

Everyone starts at 0. Roll a six-sided die and land **exactly on 100** to win. If you overshoot, stay where you are and pass the turn.

Land on a snake's head to slide down or a ladder's base to climb up. The game checks your final square for a surprise after the slide or climb.

### Surprise squares

Land on **5, 12, 33, 58 or 89** and the game rolls a special die automatically.

| Special roll | Effect |
| --- | --- |
| 0 | Roll again from your new square. |
| 1 | Skip the next player. In a two-player game, you roll again. |
| 2 | Every other player moves back five squares, stopping at 0. |

A backwards penalty never triggers another snake, ladder or surprise.

## Run the tests

From the same folder, run `python3 -m unittest -v` on macOS or Linux, or `py -m unittest -v` on Windows. The tests use fixed dice rolls to check movement, turn order, special squares, winning and keyboard controls.
