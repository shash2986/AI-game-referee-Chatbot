import random

# GAME STATE(Notebook)

game_state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "current_state": "waiting_for_move"
}

# TOOL 1: Validate Move

def validate_move(user_move: str, state: dict) -> dict:
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if user_move not in valid_moves:
        return {"valid": False, "reason": "Invalid input. This round is wasted."}

    if user_move == "bomb" and state["user_bomb_used"]:
        return {"valid": False, "reason": "Bomb already used. This round is wasted."}

    return {"valid": True}

# TOOL 2: Resolve Round

def resolve_round(user_move: str, bot_move: str) -> str:
    # Bomb rules
    if user_move == "bomb" and bot_move == "bomb":
        return "draw"
    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    # Normal Rock-Paper-Scissors rules
    if user_move == bot_move:
        return "draw"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if rules[user_move] == bot_move:
        return "user"
    else:
        return "bot"

# TOOL 3: Update Game State

def update_game_state(state: dict, winner: str, user_move: str, bot_move: str):
    if winner == "user":
        state["user_score"] += 1
    elif winner == "bot":
        state["bot_score"] += 1

    if user_move == "bomb":
        state["user_bomb_used"] = True
    if bot_move == "bomb":
        state["bot_bomb_used"] = True

    state["round"] += 1

# AGENT: Game Referee

def game_referee_agent():
    print("Welcome to Rock-Paper-Scissors-Plus!")
    print("Rules:")
    print("1. Best of 3 rounds")
    print("2. Moves: rock, paper, scissors, bomb (only once)")
    print("3. Bomb beats all, bomb vs bomb is draw\n")

    while game_state["round"] <= 3:
        print(f"--- Round {game_state['round']} ---")
        user_input = input("Enter your move (rock/paper/scissors/bomb): ").strip().lower()

        # Intent Understanding + Validation
        validation = validate_move(user_input, game_state)
        if not validation["valid"]:
            print(validation["reason"])
            game_state["round"] += 1
            continue

        # Bot move selection
        bot_move = random.choice(["rock", "paper", "scissors", "bomb"])
        if bot_move == "bomb" and game_state["bot_bomb_used"]:
            bot_move = random.choice(["rock", "paper", "scissors"])

        # Game Logic
        winner = resolve_round(user_input, bot_move)
        update_game_state(game_state, winner, user_input, bot_move)

        # Structured Output
        round_result = {
            "round": game_state["round"] - 1,
            "user_move": user_input,
            "bot_move": bot_move,
            "winner": winner,
            "score": {
                "user": game_state["user_score"],
                "bot": game_state["bot_score"]
            }
        }

        print("Round Result:", round_result)
        print()

    # Final Result
    print("=== Game Over ===")
    if game_state["user_score"] > game_state["bot_score"]:
        print("Final Result: User Wins 🎉")
    elif game_state["bot_score"] > game_state["user_score"]:
        print("Final Result: Bot Wins 🤖")
    else:
        print("Final Result: Draw 🤝")

# START AGENT

if __name__ == "__main__":
    game_referee_agent()