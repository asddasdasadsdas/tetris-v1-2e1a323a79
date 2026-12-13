import sys, time, select

try:
    import termios, tty
except ImportError:
    termios = None

from config import WIDTH, HEIGHT, INITIAL_INTERVAL, MIN_INTERVAL, INTERVAL_STEP, COLORS, RESET
from tetris_logic import Game

BLOCK = "\u25a0"
EMPTY = "."

def render(game):
    grid = [[c or EMPTY for c in row] for row in game.board]
    for dy, row in enumerate(game.piece.shape):
        for dx, cell in enumerate(row):
            if cell and 0 <= game.piece.y + dy < HEIGHT and 0 <= game.piece.x + dx < WIDTH:
                grid[game.piece.y + dy][game.piece.x + dx] = game.piece.kind
    lines = ["\033[H\033[2J", "TETRIS  Score: %d  Lines: %d  Level: %d" % (game.score, game.lines, game.level)]
    for row in grid:
        lines.append("|" + "".join(COLORS.get(c, "") + BLOCK + RESET if c != EMPTY else EMPTY for c in row) + "|")
    lines.append("Left/Right: move  Up: rotate  Down: drop  Space: hard drop  P: pause  Q: quit")
    sys.stdout.write("\n".join(lines) + "\n")
    sys.stdout.flush()

def read_key(fd):
    # Returns a token like 'LEFT', 'UP', 'SPACE', or a single character.
    ch = sys.stdin.buffer.read(1).decode(errors="ignore")
    if not ch:
        return None
    if ch == "\x1b":
        seq = sys.stdin.buffer.read(2).decode(errors="ignore")
        return {"[A": "UP", "[B": "DOWN", "[C": "RIGHT", "[D": "LEFT"}.get(seq)
    if ch == " ":
        return "SPACE"
    return ch.lower()

def main():
    if termios is None:
        print("This game requires a Unix-like terminal (Linux/macOS).")
        print("On Windows, use Windows Terminal with a POSIX environment.")
        return
    game = Game()
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    paused = False
    try:
        tty.setraw(fd)
        while not game.game_over:
            interval = max(MIN_INTERVAL, INITIAL_INTERVAL - (game.level - 1) * INTERVAL_STEP)
            render(game)
            if paused:
                key = read_key(fd)
                if key == "q":
                    break
                if key == "p":
                    paused = False
                continue
            ready, _, _ = select.select([sys.stdin], [], [], interval)
            if ready:
                key = read_key(fd)
                if key == "q":
                    break
                elif key == "p":
                    paused = True
                elif key == "LEFT":
                    game.move(-1)
                elif key == "RIGHT":
                    game.move(1)
                elif key == "UP":
                    game.rotate_piece()
                elif key == "DOWN":
                    game.step_down()
                elif key == "SPACE":
                    game.hard_drop()
            else:
                game.step_down()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
        sys.stdout.write(RESET + "\033[H\033[2J")
    print("Game over! Final score: %d  Lines: %d  Level: %d" % (game.score, game.lines, game.level))

if __name__ == "__main__":
    main()
