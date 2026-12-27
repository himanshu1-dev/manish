import random

# Board transitions: {start_square: end_square}
SNAKES = {
    16: 6,
    47: 26,
    49: 11,
    56: 53,
    62: 19,
    64: 60,
    87: 24,
    93: 73,
    95: 75,
    98: 78,
}

LADDERS = {
    1: 38,
    4: 14,
    9: 31,
    21: 42,
    28: 84,
    36: 44,
    51: 67,
    71: 91,
    80: 100,
}

WINNING_SQUARE = 100


def roll_dice():
    return random.randint(1, 6)


def move_player(player_name, current_pos):
    dice = roll_dice()
    print(f"{player_name} rolled a {dice}.")

    new_pos = current_pos + dice

    # Classic rule: must land exactly on 100 to win
    if new_pos > WINNING_SQUARE:
        print(f"Overshot 100! {player_name} stays at {current_pos}.")
        return current_pos

    print(f"{player_name} moves from {current_pos} to {new_pos}.")

    # Check for snakes or ladders
    if new_pos in SNAKES:
        final_pos = SNAKES[new_pos]
        print(f"Oh no! Bitten by a snake! Sliding down to {final_pos}.")
        return final_pos
    elif new_pos in LADDERS:
        final_pos = LADDERS[new_pos]
        print(f"Yay! Found a ladder! Climbing up to {final_pos}.")
        return final_pos

    return new_pos


def play_game():
    print("--- Welcome to Snake and Ladder! ---")
    p1_name = input("Enter Player 1 name: ").strip() or "Player 1"
    p2_name = input("Enter Player 2 name: ").strip() or "Player 2"

    positions = {p1_name: 0, p2_name: 0}
    players = [p1_name, p2_name]
    turn = 0

    while True:
        current_player = players[turn % 2]
        input(f"\n{current_player}'s turn. Press Enter to roll the dice...")

        positions[current_player] = move_player(
            current_player, positions[current_player]
        )
        print(f"Current Standings -> {p1_name}: {positions[p1_name]} | {p2_name}: {positions[p2_name]}")

        if positions[current_player] == WINNING_SQUARE:
            print(f"\n🎉 Congratulations! {current_player} wins the game! 🎉")
            break

        turn += 1


if __name__ == "__main__":
    play_game()
