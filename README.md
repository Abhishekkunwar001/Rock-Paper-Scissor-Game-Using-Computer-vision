# Rock Paper Scissors Game

A fun and interactive Rock Paper Scissors game built using computer vision. Play against an AI opponent by making hand gestures detected through your webcam!

## Description

This project uses OpenCV and cvzone's HandTrackingModule to detect hand gestures in real-time. The game allows you to compete against a computer opponent in the classic Rock Paper Scissors game. Simply make gestures with your hand, and the AI will randomly choose its move. The game tracks scores and displays them on the screen.

## Requirements

- Python 3.x
- OpenCV (opencv-python)
- cvzone

## Installation

1. Ensure you have Python 3.x installed on your system.
2. Install the required libraries using pip:

   ```
   pip install opencv-python cvzone
   ```

## How to Run

1. Clone or download the project files.
2. Ensure the `Resources` folder with images (`BG.png`, `rock.png`, `paper.png`, `scissors.png`) is in the same directory as `main.py`.
3. Run the game:

   ```
   python main.py
   ```

4. A window will open showing the game interface with your webcam feed.

## Controls

- **Start Game**: Press the 's' key to begin a new round.
- **Hand Gestures**:
  - **Rock**: Make a fist (all fingers closed).
  - **Paper**: Open your hand (all fingers extended).
  - **Scissors**: Form a peace sign (index and middle fingers extended, others closed).
- **Exit**: Press any key or close the window to exit.

## Game Rules

- After pressing 's', you have 2 seconds to make your gesture.
- The AI randomly selects Rock, Paper, or Scissors.
- Winner is determined by standard rules:
  - Rock beats Scissors
  - Scissors beats Paper
  - Paper beats Rock
- Scores are updated and displayed on the screen (AI score on the left, Player score on the right).

## Credits

Created by Abhishek Kumar
Bijayalaxmi Samal
Megha Balabantaray
