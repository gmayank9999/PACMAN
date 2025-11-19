import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from search_algorithms import bfs, dfs, astar, find_nearest_pellet

class PacmanAgent:
    def __init__(self, maze, algorithm='astar', start_pos=None):
        self.maze = maze
        self.pos = start_pos if start_pos else (1, 1)
        self.path = []
        self.algorithm = algorithm.lower()
        self.score = 0
        self.lives = 3
        self.path_index = 0
        self.target = None
        self.manual_mode = False  # True for human control, False for AI
        
    def set_algorithm(self, algorithm):
        """Change the search algorithm"""
        self.algorithm = algorithm.lower()
        self.path = []
        self.path_index = 0
    
    def plan_path_to_pellet(self):
        """Plan a path to the nearest pellet using the selected algorithm"""
        pellet_pos, path_to_pellet = find_nearest_pellet(self.maze, self.pos)
        
        if pellet_pos is None:
            return None
        
        self.target = pellet_pos
        
        # Use the selected algorithm to find path
        if self.algorithm == 'astar':
            path = astar(self.maze, self.pos, pellet_pos)
        elif self.algorithm == 'bfs':
            path = bfs(self.maze, self.pos, pellet_pos)
        elif self.algorithm == 'dfs':
            path = dfs(self.maze, self.pos, pellet_pos)
        else:
            path = astar(self.maze, self.pos, pellet_pos)  # Default to A*
        
        if path and len(path) > 1:
            # Remove current position from path
            self.path = path[1:]
            self.path_index = 0
            return self.path
        
        return None
    
    def check_collision_with_ghosts(self, ghosts):
        """Check if Pacman collides with any ghost"""
        for ghost in ghosts:
            if self.pos == ghost.pos:
                return True
        return False
    
    def move(self, ghosts=None, direction=None):
        """
        Move Pacman using the planned path (AI mode) or manual direction (human mode)
        
        Args:
            ghosts: List of ghost objects for collision detection
            direction: Tuple (dr, dc) for manual movement, None for AI mode
        """
        # Manual mode: move based on direction input
        if self.manual_mode and direction is not None:
            dr, dc = direction
            r, c = self.pos
            new_pos = (r + dr, c + dc)
            
            # Check if new position is valid
            if self.maze.is_valid_position(new_pos):
                # Check for collision with ghosts
                if ghosts:
                    collision = False
                    for ghost in ghosts:
                        if ghost.pos == new_pos:
                            collision = True
                            break
                    
                    if collision:
                        if self.lives > 0:
                            self.lives -= 1
                        return
                
                self.pos = new_pos
                
                # Collect pellet if present
                if self.maze.collect_pellet(self.pos):
                    self.score += 10
            return
        
        # AI mode: Move using the planned path
        if not self.manual_mode:
            # If no path or path exhausted, plan new path
            if not self.path or self.path_index >= len(self.path):
                if self.maze.has_pellets():
                    if not self.plan_path_to_pellet():
                        # No path found, try random move
                        self._random_move()
                        return
                else:
                    # No pellets left, stay put
                    return
            
            # Move along path
            if self.path_index < len(self.path):
                next_pos = self.path[self.path_index]
                
                # Check for collision with ghosts at next position BEFORE moving
                if ghosts:
                    # Temporarily check if any ghost is at the next position
                    collision = False
                    for ghost in ghosts:
                        if ghost.pos == next_pos:
                            collision = True
                            break
                    
                    if collision:
                        # Lose a life but don't move
                        if self.lives > 0:
                            self.lives -= 1
                        self.path = []  # Clear path to replan
                        self.path_index = 0
                        return
                
                # Safe to move
                self.pos = next_pos
                self.path_index += 1
            
            # Collect pellet if present
            if self.maze.collect_pellet(self.pos):
                self.score += 10
                # Replan path since pellet was collected
                self.path = []
                self.path_index = 0
    
    def set_manual_mode(self, manual):
        """Toggle between manual (human) and AI control"""
        self.manual_mode = manual
        if not manual:
            # Clear path when switching to AI mode
            self.path = []
            self.path_index = 0
    
    def _random_move(self):
        """Fallback: make a random valid move"""
        from random import shuffle
        r, c = self.pos
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        shuffle(directions)
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if self.maze.is_valid_position((nr, nc)):
                self.pos = (nr, nc)
                return
