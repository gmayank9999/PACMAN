import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from search_algorithms import astar

class Ghost:
    def __init__(self, maze, start_pos, color=(255, 0, 0), chase_mode=True):
        self.maze = maze
        self.pos = start_pos
        self.color = color
        self.chase_mode = chase_mode
        self.path = []
        self.path_index = 0
        self.move_counter = 0
        
    def set_chase_mode(self, mode):
        """Set chase mode (True = chase, False = scatter)"""
        self.chase_mode = mode
        self.path = []
        self.path_index = 0
    
    def plan_path_to_pacman(self, pacman_pos):
        """Plan a path to Pacman using A* algorithm"""
        if not self.chase_mode:
            return None
            
        path = astar(self.maze, self.pos, pacman_pos)
        if path and len(path) > 1:
            # Remove current position from path
            self.path = path[1:]
            self.path_index = 0
            return self.path
        return None
    
    def move(self, pacman_pos=None):
        """Move ghost towards Pacman or randomly"""
        self.move_counter += 1
        
        if self.chase_mode and pacman_pos:
            # If no path or path exhausted, plan new path
            if not self.path or self.path_index >= len(self.path):
                self.plan_path_to_pacman(pacman_pos)
            
            # Move along path
            if self.path and self.path_index < len(self.path):
                self.pos = self.path[self.path_index]
                self.path_index += 1
            else:
                self._random_move()
        else:
            # Scatter mode: move randomly
            self._random_move()
    
    def _random_move(self):
        """Make a random valid move"""
        from random import shuffle, choice
        r, c = self.pos
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        # Filter valid directions
        valid_dirs = []
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if self.maze.is_valid_position((nr, nc)):
                valid_dirs.append((nr, nc))
        
        if valid_dirs:
            self.pos = choice(valid_dirs)
