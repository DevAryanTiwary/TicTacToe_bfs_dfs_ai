# TicTacToe_bfs_dfs_ai
A Python-based Tic-Tac-Toe game featuring BFS, DFS + Minimax AI, multiple game modes, statistics, and Light/Dark themes.


Tic-Tac-Toe — BFS & DFS AI

A feature-rich Tic-Tac-Toe game built with Python and Tkinter, designed not only as a game but also as a practical demonstration of Artificial Intelligence, state-space search, BFS, DFS, and the Minimax algorithm.

The game provides multiple playing modes and allows users to compare different search strategies while enjoying a clean GUI with Light and Dark themes.

✨ Features
🎮 Human vs Human — Play against another player.
🤖 Human vs AI — Challenge an AI opponent.
🤖 AI vs AI — Watch two AI players compete.
🌳 DFS + Minimax AI — Uses Depth-First Search with Minimax to find optimal moves.
🔎 BFS-based AI — Explores the Tic-Tac-Toe state space using Breadth-First Search.
🌓 Light & Dark Mode — Switch the interface theme anytime.
🏆 Win Detection — Highlights the winning combination.
🤝 Draw Detection — Automatically detects tied games.
📊 Game Statistics — Tracks X wins, O wins, and draws.
🔢 Search Node Counter — Shows how many game states the AI explores.
🔄 New Game & Reset Statistics — Easily restart games or clear statistics.
🧠 State-Space Representation — Each board configuration is treated as a state in the game tree.
🧠 Algorithms Used

The project demonstrates two major search strategies:

DFS + Minimax

DFS recursively explores possible future game states. Minimax evaluates these states from the AI's perspective and selects the move that provides the best possible outcome.

Current Board
     ↓
Generate Possible Moves
     ↓
DFS through Game Tree
     ↓
Evaluate Win / Loss / Draw
     ↓
Minimax
     ↓
Select Best Move

BFS

BFS explores possible game states level by level, allowing the project to demonstrate how Breadth-First Search can be applied to a finite game state space.

🛠️ Technologies
Python
Tkinter — Graphical User Interface
DFS (Depth-First Search)
BFS (Breadth-First Search)
Minimax Algorithm
State-Space Search
Recursion & Backtracking
🎯 Purpose

This project was created to demonstrate how fundamental Data Structures and Algorithms concepts can be applied to a real interactive application. Tic-Tac-Toe provides a simple but effective environment for understanding game trees, state-space exploration, recursive search, and decision-making algorithms.

🚀 How to Run

Make sure Python is installed on your system, then run:

python tic_tac_toe_bfs_dfs.py

No external libraries are required because the application uses Python's built-in Tkinter library.
