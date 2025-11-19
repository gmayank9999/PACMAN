def manhattan(a, b):
    """
    Calculate Manhattan distance between two points (a, b)
    
    Manhattan distance = |x1 - x2| + |y1 - y2|
    
    This is the sum of absolute differences in row and column coordinates.
    Used as an admissible heuristic for A* pathfinding in grid-based environments.
    
    Args:
        a: Tuple (row, col) of first point
        b: Tuple (row, col) of second point
    
    Returns:
        Manhattan distance (integer)
    
    Example:
        manhattan((1, 1), (3, 4)) = |1-3| + |1-4| = 2 + 3 = 5
    """
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
