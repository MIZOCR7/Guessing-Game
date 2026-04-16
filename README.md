# Guessing Game (Tkinter)

A simple number guessing game with a graphical interface built using Python and Tkinter. The user selects a range and tries to guess the generated number within a limited number of attempts.

## Features

- User-defined range (lower and upper limits)
- Limited number of attempts (3 tries)
- Hints after each guess
- Basic input validation
- Lightweight GUI using Tkinter

## Requirements

- Python 3.x
- Tkinter (included with most Python installations)

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/guessing-game
cd guessing-game
```

## Usage

Run the script:

```bash
python main.py
```

## How It Works

1. Enter the lower and upper limits.
2. Click "Start Guessing" to generate the number.
3. Enter your guess and click "Submit".
4. You have 3 attempts to guess the correct number.

If your guess is incorrect, the program provides a hint indicating whether to go higher or lower.

## Notes

- Invalid input will reset the interface and display an error message.
- The secret number is currently printed in the console for testing purposes.

## Possible Improvements

- Add a restart option instead of resetting the entire UI
- Show remaining attempts to the user
- Improve the interface design
- Add difficulty levels
- Remove debug output from the console

## License

This project is licensed under the MIT License.
