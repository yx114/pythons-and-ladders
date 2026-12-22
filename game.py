"""Pythons and Ladders, a terminal race to square 100."""

from random import randint

FINISH = 100
COLOURS = ("Red", "Blue", "Green", "White")
SNAKES = {25: 6, 44: 23, 65: 34, 76: 28, 99: 56}
LADDERS = {8: 43, 26: 39, 38: 55, 47: 81, 66: 92}
SURPRISES = {5, 12, 33, 58, 89}


def get_num_players() -> int:
    """Ask for a game size and explain which mode it selects."""
    print("Choose 2 to play together, or 1, 3 or 4 to watch a simulation.")
    while True:
        choice = input("Players [1-4] > ").strip()
        if choice in ("1", "2", "3", "4"):
            return int(choice)
        print("Please enter 1, 2, 3 or 4.")


def pick_winner(players: dict[str, int]) -> str | None:
    """Return the winner's name once a player reaches the finish exactly."""
    for name, position in players.items():
        if position == FINISH:
            return name
    return None


def apply_surprise(players: dict[str, int], current: str) -> int:
    """Apply one special roll and return how far to advance in the turn order."""
    outcome = randint(0, 2)
    if outcome == 0:
        print(f"Surprise 0! {current} rolls again.")
        return 0
    if outcome == 1:
        print("Surprise 1! The next player misses a turn.")
        return 2

    print("Surprise 2! Everyone else moves back five squares.")
    for name in players:
        if name != current:
            # A penalty never triggers another tile, even on a snake or ladder.
            players[name] = max(0, players[name] - 5)
    return 1


def take_turn(players: dict[str, int], current: str) -> int:
    """Move one player and return the number of places to advance in turn order."""
    roll = randint(1, 6)
    start = players[current]
    square = start + roll
    if square > FINISH:
        print(f"{current} rolled {roll} and stays on {start}. You need an exact roll.")
        return 1

    print(f"{current} rolled {roll} and moved from {start} to {square}.")
    if square in SNAKES:
        square = SNAKES[square]
        print(f"Snake! Slide down to {square}.")
    elif square in LADDERS:
        square = LADDERS[square]
        print(f"Ladder! Climb up to {square}.")

    players[current] = square
    if square in SURPRISES:
        return apply_surprise(players, current)
    return 1


def request_roll(current: str) -> bool:
    """Wait for a valid command without consuming a turn."""
    while True:
        command = input(f"{current} [roll/quit] > ").strip().lower()
        if command == "roll":
            return True
        if command == "quit":
            return False
        print("Type roll to move or quit to end the game.")


def show_positions(players: dict[str, int]) -> None:
    print("  |  ".join(f"{name} {square}" for name, square in players.items()))


def play_game(players: dict[str, int], manual: bool) -> str | None:
    """Use the same turn rules for a shared keyboard and a simulation."""
    order = list(players)
    index = 0
    winner = pick_winner(players)
    while winner is None:
        current = order[index]
        if manual and not request_roll(current):
            print("Game ended.")
            return None

        advance = take_turn(players, current)
        index = (index + advance) % len(order)
        if manual:
            show_positions(players)
        winner = pick_winner(players)

    if not manual:
        show_positions(players)
    print(f"{winner} reached {FINISH} and won!")
    return winner


def main() -> None:
    print("Pythons and Ladders")
    count = get_num_players()
    players = dict.fromkeys(COLOURS[:count], 0)
    print(f"First to exactly {FINISH} wins.")
    show_positions(players)
    play_game(players, manual=count == 2)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended.")
