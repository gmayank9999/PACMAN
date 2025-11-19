from queue import Queue, PriorityQueue
from utils import manhattan

def get_neighbors(maze, pos):
    """Get valid neighboring positions"""
    r, c = pos
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < maze.rows and 0 <= nc < maze.cols:
            # Allow movement through paths (0) and pellets (2), but not walls (1)
            if maze.grid[nr][nc] in [0, 2]:
                neighbors.append((nr, nc))
    return neighbors

def bfs(maze, start, goal):
    """Breadth-First Search algorithm"""
    visited = set()
    queue = Queue()
    queue.put((start, [start]))
    visited.add(start)
    
    while not queue.empty():
        curr, path = queue.get()
        if curr == goal:
            return path
        
        for neighbor in get_neighbors(maze, curr):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.put((neighbor, path + [neighbor]))
    return None

def dfs(maze, start, goal):
    """
    Depth-First Search algorithm
    Uses iterative DFS with explicit stack to avoid recursion limits
    """
    visited = set()
    stack = [(start, [start])]
    
    while stack:
        curr, path = stack.pop()
        
        # Check if we reached the goal
        if curr == goal:
            return path
        
        # Only process if not visited
        if curr not in visited:
            visited.add(curr)
            
            # Add neighbors to stack (reverse order for consistent direction preference)
            neighbors = get_neighbors(maze, curr)
            # Reverse to maintain consistent exploration order
            neighbors.reverse()
            
            for neighbor in neighbors:
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return None

def astar(maze, start, goal):
    """
    A* Search algorithm with Manhattan heuristic
    
    Heuristic Calculation:
    - Manhattan distance = |row1 - row2| + |col1 - col2|
    - This is admissible (never overestimates) for grid-based pathfinding
    - f(n) = g(n) + h(n) where:
      * g(n) = actual cost from start to current node
      * h(n) = estimated cost from current node to goal (Manhattan distance)
    
    Returns: Shortest path from start to goal, or None if no path exists
    """
    open_set = PriorityQueue()
    open_set.put((0, start))
    came_from = {}
    g_score = {start: 0}  # Cost from start to current node
    f_score = {start: manhattan(start, goal)}  # f = g + h
    closed_set = set()
    
    while not open_set.empty():
        current_f, current = open_set.get()
        
        if current in closed_set:
            continue
            
        if current == goal:
            # Reconstruct path
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]
        
        closed_set.add(current)
        
        for neighbor in get_neighbors(maze, current):
            if neighbor in closed_set:
                continue
            
            # Cost to move to neighbor (1 step in grid)
            tentative_g = g_score[current] + 1
            
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                # f(n) = g(n) + h(n) where h(n) is Manhattan distance
                f_score[neighbor] = tentative_g + manhattan(neighbor, goal)
                open_set.put((f_score[neighbor], neighbor))
    
    return None

def find_nearest_pellet(maze, start):
    """Find the nearest pellet from starting position using BFS"""
    visited = set()
    queue = Queue()
    queue.put((start, [start]))
    visited.add(start)
    
    while not queue.empty():
        curr, path = queue.get()
        
        # Check if current position has a pellet
        if maze.grid[curr[0]][curr[1]] == 2:
            return curr, path
        
        for neighbor in get_neighbors(maze, curr):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.put((neighbor, path + [neighbor]))
    return None, None
