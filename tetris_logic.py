import random
from config import WIDTH, HEIGHT, SCORES, LINES_PER_LEVEL

SHAPES = {
    "I": [[1, 1, 1, 1]],
    "O": [[1, 1], [1, 1]],
    "T": [[0, 1, 0], [1, 1, 1]],
    "S": [[0, 1, 1], [1, 1, 0]],
    "Z": [[1, 1, 0], [0, 1, 1]],
    "J": [[1, 0, 0], [1, 1, 1]],
    "L": [[0, 0, 1], [1, 1, 1]],
}

def rotate(matrix):
    return [list(row) for row in zip(*reversed(matrix))]

class Piece:
    def __init__(self, kind, shape):
        self.kind = kind
        self.shape = shape
        self.x = WIDTH // 2 - len(shape[0]) // 2
        self.y = 0

class Game:
    def __init__(self):
        self.board = [[0] * WIDTH for _ in range(HEIGHT)]
        self.score = 0
        self.lines = 0
        self.level = 1
        self.game_over = False
        self.piece = self._new_piece()
        if not self._fits(self.piece.shape, self.piece.x, self.piece.y):
            self.game_over = True

    def _new_piece(self):
        kind = random.choice(list(SHAPES))
        return Piece(kind, [row[:] for row in SHAPES[kind]])

    def _fits(self, shape, x, y):
        for dy, row in enumerate(shape):
            for dx, cell in enumerate(row):
                if cell:
                    nx, ny = x + dx, y + dy
                    if nx < 0 or nx >= WIDTH or ny >= HEIGHT:
                        return False
                    if ny >= 0 and self.board[ny][nx]:
                        return False
        return True

    def move(self, dx):
        if self._fits(self.piece.shape, self.piece.x + dx, self.piece.y):
            self.piece.x += dx

    def rotate_piece(self):
        rotated = rotate(self.piece.shape)
        if self._fits(rotated, self.piece.x, self.piece.y):
            self.piece.shape = rotated

    def step_down(self):
        if self._fits(self.piece.shape, self.piece.x, self.piece.y + 1):
            self.piece.y += 1
            return True
        self._lock()
        return False

    def hard_drop(self):
        while self._fits(self.piece.shape, self.piece.x, self.piece.y + 1):
            self.piece.y += 1
            self.score += 2
        self._lock()

    def _lock(self):
        for dy, row in enumerate(self.piece.shape):
            for dx, cell in enumerate(row):
                if cell and 0 <= self.piece.y + dy < HEIGHT:
                    self.board[self.piece.y + dy][self.piece.x + dx] = self.piece.kind
        self._clear_lines()
        self.piece = self._new_piece()
        if not self._fits(self.piece.shape, self.piece.x, self.piece.y):
            self.game_over = True

    def _clear_lines(self):
        remaining = [row for row in self.board if 0 in row]
        cleared = HEIGHT - len(remaining)
        if cleared:
            self.board = [[0] * WIDTH for _ in range(cleared)] + remaining
            self.lines += cleared
            self.level = self.lines // LINES_PER_LEVEL + 1
            self.score += SCORES.get(cleared, 800) * self.level
