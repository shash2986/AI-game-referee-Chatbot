# AI Game Referee – Rock Paper Scissors Plus

## Overview
This project implements a minimal AI referee agent for a Rock–Paper–Scissors–Plus game using Python.  
The agent manages conversation flow, validates user input, enforces game rules, tracks state across turns, and provides structured round-by-round feedback.

The goal of this assignment is to demonstrate agent design, logical reasoning, state modeling, and tool-based architecture.

## State Model

The game state is maintained in a persistent Python dictionary outside the prompt.  
It stores:

- round: Current round number (1 to 3)
- user_score: Number of rounds won by user
- bot_score: Number of rounds won by bot
- user_bomb_used: Whether user has used bomb
- bot_bomb_used: Whether bot has used bomb
- current_state: Current phase of the game

This ensures state is not lost between turns and the agent behaves predictably.

## Agent and Tool Design

The system is designed as a single conversational agent (Game Referee) that delegates logic to explicit tools.

### Tools

1. validate_move  
   - Checks if user input is valid  
   - Enforces bomb usage constraint  

2. resolve_round  
   - Applies game rules  
   - Determines round winner (user / bot / draw)  

3. update_game_state  
   - Updates score, round number, and bomb usage  
   - Mutates the game state safely  

This separation ensures clean architecture and makes the system easy to reason about.

## Architecture Separation

The solution clearly separates:

- Intent Understanding  
  (Interpreting user input and validating it)

- Game Logic  
  (Applying rules and deciding the winner)

- Response Generation  
  (Displaying round result and score)

This mirrors real conversational agent design patterns.

## Tradeoffs

- Kept intent detection simple using direct string matching instead of NLP models to reduce complexity.
- Bot move selection is random for simplicity.
- UI is CLI-based as per assignment constraints.

## Improvements with More Time

- Add better natural language understanding for flexible inputs
- Improve conversational UX with richer prompts and guidance
- Add test cases for edge scenarios
- Support replay or extended rounds
- Integrate with real Google ADK SDK for deeper agent orchestration

## How to Run

1. Run the Python file
2. Follow the on-screen prompts
3. Play 3 rounds
4. The game ends automatically with final result