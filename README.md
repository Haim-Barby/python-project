
# 🌀 Spinning Board Game

Welcome to the *Spinning Board Game*! This isn't your average grid game—it's a terminal-based puzzle built in Python that will actively test your math and spatial reasoning. 

I built this project to combine classic board game mechanics with dynamic, shifting rules. Instead of just placing X's and O's, you're dealing with changing number bases and a board that literally spins around during gameplay.

## 🎮 What's the deal with this game?

Two players compete on a custom-sized grid (from 3x3 up to 10x10). The goal is to get a winning sequence in a row, column, or diagonal. But here is the catch:

•⁠  ⁠*The Math Twist:* Every round, the game throws a random number base at you (from base-2 binary up to base-10). You have to input a number that is valid for that specific base. The game then converts it to a standard decimal value under the hood to check if you matched the winning sequence.
•⁠  ⁠*The Spatial Twist:* Instead of placing a number on your turn, you can choose to rotate the entire board clockwise or counter-clockwise (90°, 180°, or 270°). All the values on the board will shift to new coordinates, allowing you to completely mess up your opponent's strategy!

## ✨ Key Features

•⁠  ⁠*Player & Team Management:* A built-in system to add or remove players, assign them to main groups and sub-groups, and visualize the whole hierarchy in a neat, console-printed tree.
•⁠  ⁠*Hall of Fame:* Automatically tracks total scores and ranks the Top 5 players and teams.
•⁠  ⁠*Match History:* Keeps a detailed log of past games, including who won, who lost, total rounds played, and how long the match took.
•⁠  ⁠*Thoroughly Tested:* Includes a dedicated test suite using ⁠ unittest ⁠ and ⁠ mock ⁠ to ensure the complex 2D array rotations work perfectly.

## 🚀 How to Run It

You just need Python 3 installed on your machine. No external dependencies or complicated setups required!

1.⁠ ⁠Clone this repository or download the files.
2.⁠ ⁠Open your terminal, navigate to the folder, and run the main menu:
   ```bash
   python controler.py
