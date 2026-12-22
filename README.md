<h1 align="center">🐍 Pythons &amp; Ladders</h1>

<p align="center">
  Race to 100 with friends or take on the computer.<br>
  One lucky roll can send you up a ladder or give you another turn.
</p>

<p align="center">
  <a href="https://yx114.github.io/pythons-and-ladders/"><strong>🎲 Play in your browser</strong></a>
  &nbsp; · &nbsp; <a href="#how-to-play">How to play</a>
  &nbsp; · &nbsp; <a href="#run-locally">Run locally</a>
</p>

<p align="center">
  <a href="https://yx114.github.io/pythons-and-ladders/">
    <img src="assets/board.png" width="416" alt="Play Pythons and Ladders on a 100-square board with five pythons, five ladders and five surprise stars">
  </a>
</p>

## How to play

Red starts. Click **Roll dice** or press **Space**. Follow the numbered squares and land **exactly on 100** to win. If you overshoot, you stay put and pass the turn.

Choose **New game** to switch modes.

| Browser mode | Players | How it works |
| --- | --- | --- |
| Pass & play | 2–4 | Take turns on one screen. |
| You vs computer | 2–4 | You play Red. The computer rolls for everyone else. |
| Watch a race | 1–4 | Watch the game play itself. Pause and resume whenever you like. |

### Watch your step

Climb from a ladder’s base or slide down from a python’s head. Tap a square to see where it leads. The game checks your final square for a star after each climb or slide.

Stars on **5, 12, 33, 58 and 89** trigger a special die.

| Roll | Effect |
| --- | --- |
| 0 | Roll again from your new square. |
| 1 | Skip the next player. In a two-player game, you roll again. |
| 2 | Every other player moves back five squares, stopping at 0. |

Moving backwards as a penalty never triggers another tile.

## Run locally

The browser game and the Python terminal game share the same board and rules. They run independently.

### Browser

Open `index.html` directly in your browser. The HTML, CSS, JavaScript and board graphics are all in that file.

For live updates while editing, use Node.js and npm from the project folder.

```sh
npm ci
npm run dev
```

Open the local URL printed by Vite.

### Python terminal

Use Python 3.10 or later. No third-party Python packages are required.

```sh
python3 game.py
```

Enter `2` to share a keyboard with a friend. Type `roll` to move or `quit` to stop. Choose `1`, `3` or `4` for an automatic race.

Run the Python tests with `python3 -m unittest -v`. On Windows, use `py` in place of `python3`.
