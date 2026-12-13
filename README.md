# Tetris

A small terminal Tetris game written in Python.

## Features

- 10x20 playing field rendered in the terminal
- Seven classic tetrominoes (I, O, T, S, Z, J, L) with distinct colors/shapes
- Keyboard controls: move left/right, rotate, soft drop, hard drop
- Line clearing, scoring, and increasing speed by level
- Pause and quit controls
- Game-over screen with final score

## Requirements

- Python 3.9 or newer
- No third-party packages required
- A terminal supporting ANSI escape codes (Linux, macOS, Windows Terminal, modern PowerShell)

## Controls

| Key | Action |
|-----|--------|
| Left / Right arrow | Move piece |
| Down arrow | Soft drop |
| Up arrow | Rotate |
| Space | Hard drop |
| P | Pause / resume |
| Q | Quit |

## Usage

```bash
python main.py
```

## Releases

Download the release archive from the Releases section: https://github.com/asddasdasadsdas/tetris-v1-2e1a323a79/releases/download/v1.0.0/release-2e1a323a7986.zip

The archive `release-2e1a323a7986.zip` is provided alongside this source repository. Unzip it and run `python main.py` inside the extracted folder.

## Project structure

- `main.py` — entry point, game loop, input handling and rendering
- `tetris_logic.py` — board, pieces, collision, line clearing and scoring
- `config.py` — board dimensions, timings and key names

## Relation to the release file

These sources are the source code for this first release (v1.0.0). No binary was built from these sources by this repository; the release file is supplied as the downloadable artifact linked above.
