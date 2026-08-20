import tkinter as tk
from tkinter import messagebox
from collections import deque
from functools import lru_cache

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe — BFS / DFS AI")
        self.root.resizable(False, False)

        self.mode = "Human vs AI"
        self.algorithm = "DFS + Minimax"
        self.theme = "Light"
        self.stats = {"X": 0, "O": 0, "Draws": 0}

        self.board = [""] * 9
        self.current = "X"
        self.game_over = False
        self.nodes = 0

        self.themes = {
            "Light": {
                "bg": "#f4f6f8", "panel": "#ffffff", "cell": "#ffffff",
                "text": "#212529", "muted": "#6c757d",
                "x": "#1971c2", "o": "#e03131", "win": "#2f9e44"
            },
            "Dark": {
                "bg": "#121212", "panel": "#1e1e1e", "cell": "#2b2b2b",
                "text": "#f5f5f5", "muted": "#bdbdbd",
                "x": "#4dabf7", "o": "#ff6b6b", "win": "#51cf66"
            }
        }

        self.build_ui()
        self.apply_theme()
        self.new_game()

    @property
    def c(self):
        return self.themes[self.theme]

    def build_ui(self):
        self.main = tk.Frame(self.root, padx=18, pady=18)
        self.main.pack()

        self.title = tk.Label(
            self.main, text="TIC-TAC-TOE",
            font=("Segoe UI", 24, "bold")
        )
        self.title.pack()

        self.subtitle = tk.Label(
            self.main,
            text="State-Space Search • DFS / BFS • Minimax",
            font=("Segoe UI", 10)
        )
        self.subtitle.pack(pady=(0, 12))

        controls = tk.Frame(self.main, padx=10, pady=10)
        controls.pack(fill="x", pady=(0, 12))

        tk.Label(controls, text="Mode:", font=("Segoe UI", 10, "bold")).grid(
            row=0, column=0, padx=4, pady=4
        )
        self.mode_var = tk.StringVar(value=self.mode)
        self.mode_menu = tk.OptionMenu(
            controls, self.mode_var,
            "Human vs Human", "Human vs AI", "AI vs AI",
            command=self.change_mode
        )
        self.mode_menu.grid(row=0, column=1, padx=4)

        tk.Label(controls, text="AI:", font=("Segoe UI", 10, "bold")).grid(
            row=0, column=2, padx=4
        )
        self.algorithm_var = tk.StringVar(value=self.algorithm)
        self.algorithm_menu = tk.OptionMenu(
            controls, self.algorithm_var,
            "DFS + Minimax", "BFS + Minimax",
            command=self.change_algorithm
        )
        self.algorithm_menu.grid(row=0, column=3, padx=4)

        self.theme_var = tk.StringVar(value=self.theme)
        self.theme_menu = tk.OptionMenu(
            controls, self.theme_var, "Light", "Dark",
            command=self.change_theme
        )
        self.theme_menu.grid(row=0, column=4, padx=4)

        board = tk.Frame(self.main, padx=8, pady=8)
        board.pack()

        self.buttons = []
        for i in range(9):
            b = tk.Button(
                board, text="", width=4, height=2,
                font=("Segoe UI", 30, "bold"),
                relief="flat", bd=0, cursor="hand2",
                command=lambda i=i: self.human_move(i)
            )
            b.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.buttons.append(b)

        self.status_var = tk.StringVar()
        self.status = tk.Label(
            self.main, textvariable=self.status_var,
            font=("Segoe UI", 12, "bold")
        )
        self.status.pack(pady=(12, 3))

        self.nodes_var = tk.StringVar()
        self.nodes_label = tk.Label(
            self.main, textvariable=self.nodes_var,
            font=("Segoe UI", 9)
        )
        self.nodes_label.pack()

        stats_frame = tk.Frame(self.main, padx=10, pady=8)
        stats_frame.pack(fill="x", pady=10)

        self.stats_var = tk.StringVar()
        self.stats_label = tk.Label(
            stats_frame, textvariable=self.stats_var,
            font=("Segoe UI", 10, "bold")
        )
        self.stats_label.pack()

        actions = tk.Frame(self.main)
        actions.pack()

        tk.Button(
            actions, text="🔄 New Game",
            command=self.new_game, font=("Segoe UI", 10, "bold"),
            relief="flat", padx=12, pady=7, cursor="hand2"
        ).pack(side="left", padx=5)

        tk.Button(
            actions, text="📊 Reset Statistics",
            command=self.reset_stats, font=("Segoe UI", 10, "bold"),
            relief="flat", padx=12, pady=7, cursor="hand2"
        ).pack(side="left", padx=5)

    def apply_theme(self):
        c = self.c
        self.root.configure(bg=c["bg"])

        def style(w):
            cls = w.winfo_class()
            try:
                if cls in ("Frame", "Labelframe"):
                    w.configure(bg=c["panel"])
                elif cls == "Label":
                    w.configure(bg=c["panel"], fg=c["text"])
                elif cls in ("Button", "Menubutton"):
                    w.configure(
                        bg=c["cell"], fg=c["text"],
                        activebackground=c["cell"],
                        activeforeground=c["text"]
                    )
            except tk.TclError:
                pass
            for child in w.winfo_children():
                style(child)

        style(self.root)

        # Main/background labels should match root.
        self.main.configure(bg=c["bg"])
        self.title.configure(bg=c["bg"], fg=c["text"])
        self.subtitle.configure(bg=c["bg"], fg=c["muted"])
        self.status.configure(bg=c["bg"], fg=c["text"])
        self.nodes_label.configure(bg=c["bg"], fg=c["muted"])

        self.update_board()
        self.update_stats()

    def new_game(self):
        self.board = [""] * 9
        self.current = "X"
        self.game_over = False
        self.nodes = 0
        self.update_board()
        self.update_status()

        if self.mode == "AI vs AI":
            self.root.after(350, self.ai_turn)

    def reset_stats(self):
        self.stats = {"X": 0, "O": 0, "Draws": 0}
        self.update_stats()

    def change_mode(self, _=None):
        self.mode = self.mode_var.get()
        self.new_game()

    def change_algorithm(self, _=None):
        self.algorithm = self.algorithm_var.get()
        self.new_game()

    def change_theme(self, _=None):
        self.theme = self.theme_var.get()
        self.apply_theme()

    def update_board(self):
        c = self.c
        for i, b in enumerate(self.buttons):
            b.configure(
                text=self.board[i],
                bg=c["cell"],
                activebackground=c["cell"]
            )
            if self.board[i] == "X":
                b.configure(fg=c["x"])
            elif self.board[i] == "O":
                b.configure(fg=c["o"])
            else:
                b.configure(fg=c["text"])

    def update_status(self):
        if self.game_over:
            return
        if self.mode == "Human vs Human":
            text = f"Player {self.current}'s turn"
        elif self.mode == "Human vs AI":
            text = "Your turn — You are X" if self.current == "X" else "AI is thinking…"
        else:
            text = f"AI {self.current}'s turn"
        self.status_var.set(text)
        self.nodes_var.set(f"Search nodes explored: {self.nodes}")

    def update_stats(self):
        self.stats_var.set(
            f"X Wins: {self.stats['X']}    "
            f"O Wins: {self.stats['O']}    "
            f"Draws: {self.stats['Draws']}"
        )

    @staticmethod
    def winner(board):
        lines = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]
        for a, b, c in lines:
            if board[a] and board[a] == board[b] == board[c]:
                return board[a], (a, b, c)
        if all(board):
            return "Draw", None
        return None, None

    @staticmethod
    def moves(board):
        return [i for i, x in enumerate(board) if not x]

    def human_move(self, index):
        if self.game_over or self.board[index]:
            return
        if self.mode == "AI vs AI":
            return
        if self.mode == "Human vs AI" and self.current == "O":
            return
        self.make_move(index)
        if not self.game_over and self.mode == "Human vs AI":
            self.root.after(250, self.ai_turn)

    def make_move(self, index):
        self.board[index] = self.current
        self.update_board()

        result, line = self.winner(self.board)
        if result:
            self.finish(result, line)
            return

        self.current = "O" if self.current == "X" else "X"
        self.update_status()

    def finish(self, result, line):
        self.game_over = True
        if result == "Draw":
            self.stats["Draws"] += 1
            self.status_var.set("It's a draw! 🤝")
        else:
            self.stats[result] += 1
            self.status_var.set(f"Player {result} wins! 🎉")
            if line:
                for i in line:
                    self.buttons[i].configure(
                        bg=self.c["win"], fg="white",
                        activebackground=self.c["win"]
                    )
        self.update_stats()
        self.nodes_var.set(f"Search nodes explored: {self.nodes}")

        self.root.after(250, self.ask_new_game)

    def ask_new_game(self):
        if messagebox.askyesno("Game Over", "Start a new game?"):
            self.new_game()

    def ai_turn(self):
        if self.game_over:
            return
        if self.mode == "Human vs AI" and self.current != "O":
            return

        self.nodes = 0
        move = (
            self.best_move_dfs()
            if self.algorithm == "DFS + Minimax"
            else self.best_move_bfs()
        )
        if move is not None:
            self.make_move(move)
        if self.mode == "AI vs AI" and not self.game_over:
            self.root.after(300, self.ai_turn)

    # ---------------- DFS + Minimax ----------------
    def best_move_dfs(self):
        board = tuple(self.board)
        ai = self.current
        best_score = -float("inf")
        best_move = None

        for move in self.moves(board):
            b = list(board)
            b[move] = ai
            score = self.minimax(tuple(b), False, ai, 0)
            if score > best_score:
                best_score, best_move = score, move
        return best_move

    @lru_cache(maxsize=None)
    def minimax(self, board, maximizing, ai, depth):
        self.nodes += 1
        result, _ = self.winner(board)

        if result:
            if result == "Draw":
                return 0
            return (10 - depth) if result == ai else (depth - 10)

        opponent = "O" if ai == "X" else "X"

        if maximizing:
            value = -float("inf")
            for move in self.moves(board):
                b = list(board)
                b[move] = ai
                value = max(value, self.minimax(tuple(b), False, ai, depth + 1))
            return value

        value = float("inf")
        for move in self.moves(board):
            b = list(board)
            b[move] = opponent
            value = min(value, self.minimax(tuple(b), True, ai, depth + 1))
        return value

    # ---------------- BFS + Minimax ----------------
    def best_move_bfs(self):
        # BFS explores the complete state space level-by-level.
        # Each root move is tracked independently; terminal states are
        # scored from the AI's perspective.
        start = tuple(self.board)
        ai = self.current
        queue = deque()

        for move in self.moves(start):
            b = list(start)
            b[move] = ai
            queue.append((tuple(b), "O" if ai == "X" else "X", move, 1))

        best_move = None
        best_score = -float("inf")

        while queue:
            board, player, root_move, depth = queue.popleft()
            self.nodes += 1

            result, _ = self.winner(board)
            if result:
                score = self.terminal_score(result, ai, depth)
                if score > best_score:
                    best_score = score
                    best_move = root_move
                continue

            for move in self.moves(board):
                b = list(board)
                b[move] = player
                next_player = "O" if player == "X" else "X"
                queue.append((tuple(b), next_player, root_move, depth + 1))

        return best_move

    @staticmethod
    def terminal_score(result, ai, depth):
        if result == "Draw":
            return 0
        if result == ai:
            return 10 - depth
        return depth - 10


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
