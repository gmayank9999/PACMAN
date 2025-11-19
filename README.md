# Automated PACMAN AI

## Project Description
This project implements an automated PACMAN game using Python and Pygame, where PACMAN acts as an intelligent agent using search algorithms (A*, BFS, DFS) to navigate a maze, collect pellets, and avoid ghosts. The game demonstrates key AI concepts including pathfinding algorithms, heuristic search, and adversarial AI for the ghosts.

**Perfect for AI course demonstrations and learning!**

---

## Features

### ✅ AI Implementation
- **Pacman AI Agent**: Uses A*, BFS, or DFS to intelligently navigate and collect pellets
- **Smart Ghost AI**: Ghosts use A* pathfinding to chase Pacman
- **Path Visualization**: See the AI's planned path in real-time
- **Algorithm Comparison**: Switch between A*, BFS, and DFS on the fly to compare performance

### ✅ Game Features
- **Intelligent Pellet Collection**: Pacman finds and collects nearest pellets using search algorithms
- **Dynamic Ghost Behavior**: Smart ghosts chase Pacman using A* pathfinding
- **Human Play Mode**: Toggle between AI and manual control (arrow keys)
- **Level System**: 3 difficulty levels with increasing ghost count and speed
- **Score System**: Earn points for collecting pellets (10 points per pellet)
- **Lives System**: Start with 3 lives, lose one when caught by a ghost
- **Win/Lose Conditions**: Win by collecting all pellets, lose if all lives are lost
- **Level Progression**: Automatically advance to next level upon completion
- **Enhanced UI**: Real-time display of score, pellets remaining, algorithm in use, lives, level, and mode

### ✅ Technical Features
- **Multiple Search Algorithms**: 
  - **A*** (A-Star): Optimal pathfinding with Manhattan heuristic
  - **BFS** (Breadth-First Search): Guarantees shortest path
  - **DFS** (Depth-First Search): Explores paths deeply
- **Collision Detection**: Smart collision handling between Pacman and ghosts
- **Maze Generation**: Customizable maze layout via text file

---

## Repository Structure

```
PACMAN-Game/
│
├── src/             # Source code (game logic, agents, algorithms)
├── assets/          # Game assets (sprites, sounds)
├── tests/           # Unit tests
├── maze_layout.txt  # Maze design file
├── requirements.txt # Python dependencies
├── README.md        # Project documentation
├── .gitignore
```

---

## Project Setup & Installation

### 1. Clone the Repository

```
git clone https://github.com/BonheurByiringiro/PACMAN-Game.git
cd PACMAN-Game
```

### 2. (Recommended) Create and Activate a Virtual Environment

**Windows:**
```
python -m venv venv
venv\Scripts\activate
```
**Mac/Linux:**
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Project Dependencies

```
pip install -r requirements.txt
```

---

## How to Run

1. Ensure you’re in the project root directory.
2. Launch the game:
   ```bash
   python -m src.main
   ```
   Or:
   ```bash
   python src/main.py
   ```

### Game Controls

#### AI Mode Controls:
- **1**: Switch to **A*** algorithm (Optimal pathfinding)
- **2**: Switch to **BFS** algorithm (Breadth-First Search)
- **3**: Switch to **DFS** algorithm (Depth-First Search)
- **M** or **H**: Toggle to **Human/Manual Mode**
- **L**: Change Level (1, 2, or 3)
- **R**: Restart current level

#### Human Mode Controls:
- **Arrow Keys**: Move Pacman (Up, Down, Left, Right)
- **M** or **H**: Toggle back to **AI Mode**
- **L**: Change Level (1, 2, or 3)
- **R**: Restart current level

#### General:
- **ESC/Close Window**: Quit game

### Gameplay

#### AI Mode:
- Pacman automatically navigates using the selected AI algorithm to collect all pellets
- Ghosts chase Pacman using A* pathfinding
- Green lines show Pacman's planned path
- Collect all pellets to win
- Avoid ghosts to preserve lives

#### Human Mode:
- Control Pacman manually with arrow keys
- Test your skills against AI ghosts
- Collect all pellets to win

### Level System

- **Level 1 (Easy)**: 2 Ghosts, slower ghost speed
- **Level 2 (Medium)**: 3 Ghosts, moderate ghost speed
- **Level 3 (Hard)**: 3 Ghosts, faster ghost speed

Complete all levels to win the game!

---

## AI Algorithms Explained

### A* (A-Star) - Recommended
- **Type**: Best-first search with heuristic
- **Heuristic**: Manhattan distance
- **Heuristic Calculation**: `h(n) = |row₁ - row₂| + |col₁ - col₂|`
  - This is the sum of absolute differences in row and column coordinates
  - Example: Distance from (1,1) to (3,4) = |1-3| + |1-4| = 2 + 3 = 5
- **Formula**: `f(n) = g(n) + h(n)`
  - `g(n)` = actual cost from start to current node
  - `h(n)` = estimated cost from current node to goal (Manhattan distance)
- **Optimality**: Yes, finds shortest path when heuristic is admissible (never overestimates)
- **Performance**: Fast and efficient
- **Use Case**: Best for optimal pathfinding

### BFS (Breadth-First Search)
- **Type**: Uninformed search
- **Optimality**: Yes, always finds shortest path
- **Performance**: Explores all nodes at current depth before going deeper
- **Use Case**: Guarantees shortest path

### DFS (Depth-First Search)
- **Type**: Uninformed search
- **Optimality**: No, may not find shortest path
- **Performance**: Explores deep paths first
- **Use Case**: Demonstrates difference from optimal algorithms

### Ghost AI
- Ghosts use **A* pathfinding** to chase Pacman
- Provides adversarial AI challenge
- Each ghost has a unique color and starting position

---

## How to Contribute

- **Branch Creation:**  
  ```
  git checkout -b feature-your-feature-name
  ```
- **Push Changes:**  
  ```
  git add .
  git commit -m "Describe your changes"
  git push origin feature-your-feature-name
  ```
- **Open a Pull Request for review.**

---

## Requirements

- Python 3.7+
- Pygame 2.0+

## Project Structure

```
PACMAN-Game/
│
├── src/
│   ├── main.py              # Main game loop and UI
│   ├── maze.py              # Maze class with game state management
│   ├── pacman_agent.py      # Intelligent Pacman agent with AI algorithms
│   ├── ghosts.py            # Smart ghost AI with pathfinding
│   ├── search_algorithms.py # A*, BFS, DFS implementations
│   └── utils.py             # Utility functions (Manhattan distance)
│
├── tests/                   # Unit tests
├── maze_layout.txt          # Customizable maze layout
├── requirements.txt         # Python dependencies
└── README.md               # Project documentation
```

### File Descriptions

- **`main.py`**: Game loop, event handling, rendering, and game state management
- **`pacman_agent.py`**: Pacman AI agent implementing pellet-finding and path planning
- **`ghosts.py`**: Ghost AI using A* to chase Pacman
- **`search_algorithms.py`**: Complete implementations of A*, BFS, DFS, and pellet finding
- **`maze.py`**: Maze representation with pellet tracking and collision detection
- **`maze_layout.txt`**: Text file defining maze (0=path, 1=wall, 2=pellet)

---

## Troubleshooting

- Problems with dependencies?  
  Ensure Python and pip are correctly installed and added to your system PATH.
- Pygame or graphics issues?  
  Upgrade Pygame and check for driver updates.

---

## Authors & Contributors

- Bonheur Byiringiro
- Tessy Pauline Mugisha
- Arsene Manzi
