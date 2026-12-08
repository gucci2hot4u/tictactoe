"""Крестики-нолики: игра на tkinter (против компьютера или вдвоём)."""
import random
import tkinter as tk

WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8),
             (0, 4, 8), (2, 4, 6)]

BG, PANEL, GRID = "#1e1f2b", "#272a3a", "#3b4060"
X_COL, O_COL, TEXT, WIN_COL = "#ff6b81", "#4dd0e1", "#e8eaf6", "#ffd54f"
SIZE, PAD = 360, 30
CELL = (SIZE - 2 * PAD) / 3


def winner(board):
    """Возвращает (символ победителя, линия) или (None, None)."""
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], (a, b, c)
    return None, None


def minimax(board, player, ai, depth=0):
    w, _ = winner(board)
    if w == ai:
        return 10 - depth
    if w:
        return depth - 10
    if all(board):
        return 0
    other = "O" if player == "X" else "X"
    scores = []
    for m in (i for i, v in enumerate(board) if not v):
        board[m] = player
        scores.append(minimax(board, other, ai, depth + 1))
        board[m] = None
    return max(scores) if player == ai else min(scores)


def best_move(board, ai):
    human = "X" if ai == "O" else "O"
    moves = [i for i, v in enumerate(board) if not v]
    scored = []
    for m in moves:
        board[m] = ai
        scored.append((minimax(board, human, ai, 1), m))
        board[m] = None
    top = max(s for s, _ in scored)
    return random.choice([m for s, m in scored if s == top])


class Game(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Крестики-нолики")
        self.configure(bg=BG)
        self.resizable(False, False)

        self.mode = tk.StringVar(value="ai")
        self.level = tk.StringVar(value="hard")
        self.scores = {"X": 0, "O": 0, "draw": 0}
        self.starter = "O"  # первый new_round переключит на X
        self.busy = False
        self._build_ui()
        self.next_round()

    # ---------- интерфейс ----------
    def _build_ui(self):
        opts = dict(bg=BG, fg=TEXT, selectcolor=PANEL, activebackground=BG,
                    activeforeground=TEXT, font=("Segoe UI", 10), bd=0,
                    highlightthickness=0)

        top = tk.Frame(self, bg=BG)
        top.pack(padx=16, pady=(14, 4), fill="x")
        for text, val in (("Против компьютера", "ai"), ("Вдвоём", "pvp")):
            tk.Radiobutton(top, text=text, value=val, variable=self.mode,
                           command=self.reset_all, **opts).pack(side="left", padx=4)

        lvl = tk.Frame(self, bg=BG)
        lvl.pack(padx=16, pady=2, fill="x")
        tk.Label(lvl, text="Сложность:", bg=BG, fg=GRID,
                 font=("Segoe UI", 10)).pack(side="left", padx=(4, 6))
        for text, val in (("Лёгкая", "easy"), ("Средняя", "medium"), ("Сложная", "hard")):
            tk.Radiobutton(lvl, text=text, value=val, variable=self.level,
                           command=self.reset_all, **opts).pack(side="left", padx=2)

        self.score_lbl = tk.Label(self, bg=BG, fg=TEXT, font=("Segoe UI", 11, "bold"))
        self.score_lbl.pack(pady=(10, 2))
        self.status_lbl = tk.Label(self, bg=BG, fg=WIN_COL, font=("Segoe UI", 13, "bold"))
        self.status_lbl.pack(pady=(0, 6))

        self.canvas = tk.Canvas(self, width=SIZE, height=SIZE, bg=PANEL,
                                highlightthickness=0, cursor="hand2")
        self.canvas.pack(padx=16)
        self.canvas.bind("<Button-1>", self.on_click)

        bottom = tk.Frame(self, bg=BG)
        bottom.pack(pady=12)
        btn = dict(bg=PANEL, fg=TEXT, activebackground=GRID, activeforeground=TEXT,
                   relief="flat", bd=0, padx=14, pady=6, font=("Segoe UI", 10),
                   cursor="hand2")
        tk.Button(bottom, text="Новая партия", command=self.next_round, **btn).pack(side="left", padx=6)
        tk.Button(bottom, text="Сбросить счёт", command=self.reset_all, **btn).pack(side="left", padx=6)

    def update_labels(self):
        ai = self.mode.get() == "ai"
        n1, n2 = ("Вы (X)", "Компьютер (O)") if ai else ("Игрок X", "Игрок O")
        self.score_lbl.config(
            text=f"{n1}: {self.scores['X']}   {n2}: {self.scores['O']}   Ничьи: {self.scores['draw']}")
        if self.over:
            return
        if ai:
            self.status_lbl.config(text="Ваш ход (X)" if self.turn == "X" else "Компьютер думает…")
        else:
            self.status_lbl.config(text=f"Ход: {self.turn}")

    # ---------- отрисовка ----------
    def center(self, i):
        r, c = divmod(i, 3)
        return PAD + (c + 0.5) * CELL, PAD + (r + 0.5) * CELL

    def draw(self):
        cv = self.canvas
        cv.delete("all")
        for i in (1, 2):
            p = PAD + i * CELL
            cv.create_line(p, PAD + 8, p, SIZE - PAD - 8, fill=GRID, width=6, capstyle="round")
            cv.create_line(PAD + 8, p, SIZE - PAD - 8, p, fill=GRID, width=6, capstyle="round")
        for i, v in enumerate(self.board):
            if not v:
                continue
            cx, cy = self.center(i)
            if v == "X":
                d = 26
                cv.create_line(cx - d, cy - d, cx + d, cy + d, fill=X_COL, width=10, capstyle="round")
                cv.create_line(cx - d, cy + d, cx + d, cy - d, fill=X_COL, width=10, capstyle="round")
            else:
                r = 28
                cv.create_oval(cx - r, cy - r, cx + r, cy + r, outline=O_COL, width=10)
        if self.win_line:
            x1, y1 = self.center(self.win_line[0])
            x2, y2 = self.center(self.win_line[2])
            cv.create_line(x1, y1, x2, y2, fill=WIN_COL, width=8, capstyle="round")

    # ---------- логика ----------
    def reset_all(self):
        self.scores = {"X": 0, "O": 0, "draw": 0}
        self.starter = "O"
        self.next_round()

    def next_round(self):
        self.starter = "O" if self.starter == "X" else "X"
        self.board = [None] * 9
        self.turn = self.starter
        self.over = False
        self.busy = False
        self.win_line = None
        self.update_labels()
        self.draw()
        self.maybe_ai()

    def on_click(self, e):
        if self.over or self.busy:
            return
        col, row = int((e.x - PAD) // CELL), int((e.y - PAD) // CELL)
        if not (0 <= col < 3 and 0 <= row < 3):
            return
        i = row * 3 + col
        if self.board[i]:
            return
        if self.mode.get() == "ai" and self.turn != "X":
            return
        self.place(i)

    def place(self, i):
        self.board[i] = self.turn
        w, line = winner(self.board)
        if w:
            self.finish(w, line)
        elif all(self.board):
            self.finish(None, None)
        else:
            self.turn = "O" if self.turn == "X" else "X"
            self.update_labels()
            self.maybe_ai()
        self.draw()

    def finish(self, w, line):
        self.over = True
        self.win_line = line
        if w:
            self.scores[w] += 1
            if self.mode.get() == "ai":
                msg = "Вы победили! 🎉" if w == "X" else "Компьютер победил"
            else:
                msg = f"Победил {w}!"
        else:
            self.scores["draw"] += 1
            msg = "Ничья"
        self.status_lbl.config(text=msg)
        self.update_labels()

    def maybe_ai(self):
        if self.mode.get() == "ai" and self.turn == "O" and not self.over:
            self.busy = True
            self.after(400, self.ai_move)

    def ai_move(self):
        self.busy = False
        if self.over:
            return
        level = self.level.get()
        free = [i for i, v in enumerate(self.board) if not v]
        smart = level == "hard" or (level == "medium" and random.random() < 0.6)
        self.place(best_move(self.board, "O") if smart else random.choice(free))


if __name__ == "__main__":
    Game().mainloop()
