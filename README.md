# Mid-project
# Mid Project - Python Treasure Game

This repository contains a Python mid-project for practicing file handling, user input, JSON storage, and basic Python functions.

The main project is a small terminal-based **Treasure Game**. The game creates a text file with hidden treasure text, lets the player move forward or backward by character index, and saves the best scores to a JSON file.

## Project Description

The goal of the game is to find all characters of the word `Treasure` inside a generated text file.

The player starts at index `0` and chooses:

1. Direction: forward or backward  
2. Number of characters to move

The file is treated like a circular list. This means that if the player moves beyond the end of the file, the index wraps back to the beginning.

Example:

```text
File length = 100
Current index = 10
Move forward 250 -> 250 % 100 = 50 -> new index = 60
Move forward 100 -> stays at index 10
Move backward 30 -> wraps to index 80
```

When the player lands on characters that belong to the word `Treasure`, the game reveals them. After all treasure characters are found, the game saves the player's score.

Lower score is better because the score is the number of moves used to find the treasure.

## Repository Files

| File | Description |
|---|---|
| `game treasure.py` | Main treasure game script |
| `treasure.txt` | Generated file that contains the hidden treasure text |
| `scores.json` | Stores the top scores in JSON format |
| `q2-5.py` | Additional Python exercises and helper functions |
| `file.txt` | Sample text file used by exercises |
| `file1.txt` | Sample input file |
| `file2.txt` | Sample output file, used by reverse-writing exercise |

## Features

- Creates a new `treasure.txt` file automatically
- Generates random text before and after the word `Treasure`
- Allows circular movement through the file content
- Supports forward and backward movement
- Counts how many moves the player used
- Saves scores to `scores.json`
- Keeps the best 10 scores
- Includes additional file-handling exercises

## Requirements

- Python 3.x
- No external Python packages are required

The project uses only built-in Python modules:

```python
os
random
datetime
json
```

## How to Run the Treasure Game

Clone the repository:

```bash
git clone https://github.com/Itayhu12/Mid-project.git
cd Mid-project
```

Run the game:

```bash
python "game treasure.py"
```

On Windows, you can also run:

```powershell
python "game treasure.py"
```

## How to Play

When the game starts, it creates a new `treasure.txt` file and hides the word `Treasure` inside it.

You will be asked:

```text
Where you want to move? [1- forward 2-backwards]
How many characters?
```

Choose:

- `1` to move forward
- `2` to move backward
- A number of characters to move

The game prints your current index after each move.

If you land on a character that is part of the treasure word, the game prints that character.

When all treasure characters are found, the game ends and asks for your name. Your score is saved in `scores.json`.

## Score System

The score is based on the number of moves.

Example score entry:

```json
{
  "name": "Itay",
  "score": 10,
  "date": "2026-04-22T20:50:52.984998"
}
```

The best scores are sorted from lowest to highest score. The file keeps only the top 10 scores.

## Additional Python Exercises

The file `q2-5.py` contains extra Python practice functions.

### `GetFileSize(path)`

Receives a file path and returns the file size in bytes.

### `ValidateStringFormat(string)`

Validates that a string has this format:

```text
3 uppercase letters + 4 digits + 2 lowercase letters
```

Example valid string:

```text
ABC1234ab
```

### `GetSumSize(fileslist)`

Receives a list of file paths and returns the total size of all existing files.

### `GetWordsFromFile(file_path)`

Reads a file and returns a set of unique words or lines without duplicates.

### `WriteReverse(in_file, out_file)`

Reads the content of one file and writes it in reverse order into another file.

## Example Usage

```python
from pathlib import Path

# Example: get file size
size = Path("file1.txt").stat().st_size
print(size)
```

Or run the existing helper script:

```bash
python q2-5.py
```

## Notes

- `treasure.txt` is recreated when the game starts.
- `scores.json` stores the game history and best results.
- The game currently runs in the terminal only.
- File paths are relative to the project folder.

## Suggested Future Improvements

- Add input validation for empty values
- Add a menu screen
- Add an option to show the top 10 scores before starting
- Split the code into smaller modules
- Rename `game treasure.py` to `game_treasure.py` to make imports easier
- Add unit tests for the helper functions
- Add better comments and error handling

## Author

Created by Itay Hugi as part of a DevSecOps mid-project.
