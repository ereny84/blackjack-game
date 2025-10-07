# 🃏 Blackjack Game

A console-based Blackjack game developed in Python. Simple and fun card game implementation.

## 📋 Features

- **Classic Blackjack rules**: Get as close to 21 as possible without going over
- **Player options**: Hit, Stand, Double down
- **Smart Ace calculation**: Ace automatically calculated as 1 or 11
- **Betting system**: Starting balance of $500
- **Game history**: All games automatically logged to file
- **Continuous play**: Play as many rounds as you want

## 🎮 How to Play

1. Start the game
2. Enter your bet amount
3. Your cards and dealer's visible card are shown
4. Choose your action:
   - **Hit**: Draw another card
   - **Stand**: Keep your current hand
   - **Double**: Double your bet and draw one card (first turn only)
5. Dealer stands on 17 or higher
6. Results are compared and winner is determined

## 🏆 Winning Conditions

- **Blackjack**: Exactly 21 (2.5x payout)
- **Regular win**: Higher score than dealer (2x payout)
- **Dealer bust**: Dealer goes over 21, player wins
- **Push**: Tie game (bet returned)

## 🚀 Installation and Running

### Requirements
- Python 3.6 or higher
- Standard Python libraries (no additional installation required)

### Running the Game
```bash
python blackjack.py
```

## 📊 Game Logs

The game automatically saves to `bj_log2.txt` after each round. The log file contains:
- Dealer cards and points
- Player cards and points
- Winner
- Bet amount

## 🎯 Game Strategies

- **Basic strategy**: Make decisions based on dealer's visible card when you have 12-16
- **Ace usage**: Play more aggressively when you have an Ace
- **Double down**: Consider when you have 9, 10, or 11 points
- **Bankroll management**: Manage your balance carefully

## 🔧 Code Structure

- `calculate_points()`: Calculates the point value of cards in hand
- `log_operation()`: Saves game results to file
- Main game loop: User input handling and game logic

## 📝 Development Notes

The project is built entirely with Python's standard libraries:
- `random`: For shuffling the deck
- `time`: For game flow delays

## 🤝 Contributing

This project was developed for educational purposes. Feel free to submit pull requests with suggestions and improvements.

## 📄 License

This project is open source and available for educational purposes.

---
**Good luck and have fun! 🎰**