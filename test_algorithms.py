"""
Test script to verify A*, BFS, and DFS algorithms work correctly
Run this to verify all algorithms before AI evaluation
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.maze import Maze
from src.search_algorithms import astar, bfs, dfs

def test_algorithms():
    """Test all three algorithms with a simple maze"""
    print("=" * 60)
    print("ALGORITHM VERIFICATION TEST")
    print("=" * 60)
    
    # Create a simple test maze
    test_maze_data = [
        [1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1]
    ]
    
    # Create temporary maze file
    test_maze_file = "test_maze.txt"
    with open(test_maze_file, "w") as f:
        for row in test_maze_data:
            f.write(" ".join(map(str, row)) + "\n")
    
    try:
        maze = Maze(test_maze_file)
        start = (1, 1)
        goal = (3, 5)
        
        print(f"\nTest Maze: {maze.rows}x{maze.cols}")
        print(f"Start: {start}")
        print(f"Goal: {goal}")
        print()
        
        # Test A*
        print("Testing A* Algorithm...")
        path_astar = astar(maze, start, goal)
        if path_astar:
            print(f"✓ A* SUCCESS: Found path of length {len(path_astar)}")
            print(f"  Path: {path_astar[:5]}...{path_astar[-3:] if len(path_astar) > 5 else path_astar}")
        else:
            print("✗ A* FAILED: No path found")
            return False
        
        # Test BFS
        print("\nTesting BFS Algorithm...")
        path_bfs = bfs(maze, start, goal)
        if path_bfs:
            print(f"✓ BFS SUCCESS: Found path of length {len(path_bfs)}")
            print(f"  Path: {path_bfs[:5]}...{path_bfs[-3:] if len(path_bfs) > 5 else path_bfs}")
            # BFS should find shortest path
            if len(path_bfs) <= len(path_astar):
                print("  ✓ BFS path length is optimal (≤ A* path)")
            else:
                print("  ⚠ BFS path longer than expected")
        else:
            print("✗ BFS FAILED: No path found")
            return False
        
        # Test DFS
        print("\nTesting DFS Algorithm...")
        path_dfs = dfs(maze, start, goal)
        if path_dfs:
            print(f"✓ DFS SUCCESS: Found path of length {len(path_dfs)}")
            print(f"  Path: {path_dfs[:5]}...{path_dfs[-3:] if len(path_dfs) > 5 else path_dfs}")
            # DFS may find longer path, that's expected
            print("  ℹ DFS may find longer path (this is expected)")
        else:
            print("✗ DFS FAILED: No path found")
            return False
        
        # Verify all paths are valid
        print("\nVerifying path validity...")
        all_valid = True
        
        for name, path in [("A*", path_astar), ("BFS", path_bfs), ("DFS", path_dfs)]:
            if path[0] != start:
                print(f"✗ {name}: Path doesn't start at start position")
                all_valid = False
            elif path[-1] != goal:
                print(f"✗ {name}: Path doesn't end at goal position")
                all_valid = False
            else:
                # Check path continuity
                for i in range(len(path) - 1):
                    r1, c1 = path[i]
                    r2, c2 = path[i+1]
                    dr, dc = abs(r1 - r2), abs(c1 - c2)
                    if not ((dr == 1 and dc == 0) or (dr == 0 and dc == 1)):
                        print(f"✗ {name}: Invalid step from {path[i]} to {path[i+1]}")
                        all_valid = False
                        break
                else:
                    print(f"✓ {name}: Path is valid")
        
        print("\n" + "=" * 60)
        if all_valid:
            print("✓ ALL ALGORITHMS VERIFIED AND WORKING CORRECTLY!")
            print("=" * 60)
            return True
        else:
            print("✗ SOME ALGORITHMS HAVE ISSUES")
            print("=" * 60)
            return False
            
    finally:
        # Clean up
        if os.path.exists(test_maze_file):
            os.remove(test_maze_file)

if __name__ == "__main__":
    success = test_algorithms()
    sys.exit(0 if success else 1)

