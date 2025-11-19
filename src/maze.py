import pygame

class Maze:
    def __init__(self, filename):
        self.grid = []
        with open(filename, "r") as f:
            for line in f:
                self.grid.append([int(c) for c in line.strip().split()])
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])
        self.start_pellets = self.count_pellets()
        self.current_pellets = self.start_pellets
    
    def count_pellets(self):
        """Count total pellets in the maze"""
        count = 0
        for row in self.grid:
            count += row.count(2)
        return count
    
    def get_pellet_positions(self):
        """Get all pellet positions"""
        pellets = []
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == 2:
                    pellets.append((r, c))
        return pellets
    
    def has_pellets(self):
        """Check if there are any pellets left"""
        return self.current_pellets > 0
    
    def collect_pellet(self, pos):
        """Collect a pellet at given position"""
        r, c = pos
        if self.grid[r][c] == 2:
            self.grid[r][c] = 0
            self.current_pellets -= 1
            return True
        return False
    
    def is_valid_position(self, pos):
        """Check if position is valid (not a wall)"""
        r, c = pos
        if 0 <= r < self.rows and 0 <= c < self.cols:
            return self.grid[r][c] != 1
        return False

    def draw(self, screen, pacman, ghosts=None, path=None, algorithm_name=""):
        """Draw the maze, pacman, ghosts, and optional path visualization"""
        tile = 30
        screen.fill((0, 0, 0))
        
        # Draw maze
        colors = {
            0: (0, 0, 0),      # Path - Black
            1: (0, 0, 255),    # Wall - Blue
            2: (255, 255, 255) # Pellet - White
        }
        
        for r in range(self.rows):
            for c in range(self.cols):
                rect = pygame.Rect(c * tile, r * tile + 65, tile, tile)
                color = colors.get(self.grid[r][c], (0, 0, 0))
                pygame.draw.rect(screen, color, rect)
                
                # Draw pellets as circles
                if self.grid[r][c] == 2:
                    center = (c * tile + tile // 2, r * tile + tile // 2 + 65)
                    pygame.draw.circle(screen, (255, 255, 255), center, 4)
                
                # Draw wall borders
                if self.grid[r][c] == 1:
                    pygame.draw.rect(screen, (100, 100, 255), rect, 1)
        
        # Draw path if provided
        if path and len(path) > 1:
            for i in range(len(path) - 1):
                start = (path[i][1] * tile + tile // 2, path[i][0] * tile + tile // 2 + 65)
                end = (path[i+1][1] * tile + tile // 2, path[i+1][0] * tile + tile // 2 + 65)
                pygame.draw.line(screen, (100, 255, 100), start, end, 2)
        
        # Draw ghosts
        if ghosts:
            for ghost in ghosts:
                g_r, g_c = ghost.pos
                center = (g_c * tile + tile // 2, g_r * tile + tile // 2 + 65)
                pygame.draw.circle(screen, ghost.color, center, 12)
                # Draw eyes
                pygame.draw.circle(screen, (255, 255, 255), (center[0] - 3, center[1] - 3), 3)
                pygame.draw.circle(screen, (255, 255, 255), (center[0] + 3, center[1] - 3), 3)
                pygame.draw.circle(screen, (0, 0, 0), (center[0] - 3, center[1] - 3), 1)
                pygame.draw.circle(screen, (0, 0, 0), (center[0] + 3, center[1] - 3), 1)
        
        # Draw PACMAN (adjusted for new UI height)
        p_r, p_c = pacman.pos
        center = (p_c * tile + tile // 2, p_r * tile + tile // 2 + 65)
        pygame.draw.circle(screen, (255, 255, 0), center, 12)
        
        # Draw UI information with better styling
        font = pygame.font.Font(None, 24)
        font_bold = pygame.font.Font(None, 26)
        
        screen_width = screen.get_width()
        
        # Background panel for UI (increased height to accommodate all elements)
        ui_panel = pygame.Rect(0, 0, screen_width, 65)
        pygame.draw.rect(screen, (20, 20, 40), ui_panel)
        pygame.draw.line(screen, (100, 100, 150), (0, 65), (screen_width, 65), 2)
        
        # Left column: Score and Pellets
        score_text = font_bold.render(f"Score: {pacman.score}", True, (255, 215, 0))
        screen.blit(score_text, (10, 10))
        
        # Pellets with progress indicator
        pellets_collected = self.start_pellets - self.current_pellets
        pellet_progress = pellets_collected / self.start_pellets if self.start_pellets > 0 else 0
        pellets_text = font.render(f"Pellets: {self.current_pellets}/{self.start_pellets}", True, (255, 255, 255))
        screen.blit(pellets_text, (10, 35))
        
        # Progress bar for pellets (shows collected progress)
        bar_width = min(150, screen_width // 4)
        bar_height = 4
        bar_x, bar_y = 10, 55
        pygame.draw.rect(screen, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height))
        if pellet_progress > 0:
            progress_color = (0, 255, 0) if pellet_progress > 0.5 else (255, 200, 0) if pellet_progress > 0.25 else (255, 100, 0)
            pygame.draw.rect(screen, progress_color, (bar_x, bar_y, int(bar_width * pellet_progress), bar_height))
        
        # Middle column: Algorithm
        algo_color = (100, 255, 100) if algorithm_name == "ASTAR" else (100, 200, 255) if algorithm_name == "BFS" else (255, 200, 100)
        algorithm_text = font.render(f"Algorithm: {algorithm_name}", True, algo_color)
        algo_x = min(180, screen_width // 3)
        screen.blit(algorithm_text, (algo_x, 10))
        
        # Lives with indicators - positioned next to lives text
        lives_color = (255, 100, 100) if pacman.lives <= 1 else (255, 200, 100) if pacman.lives == 2 else (100, 255, 100)
        lives_text = font_bold.render(f"Lives:", True, lives_color)
        lives_x = min(180, screen_width // 3)
        screen.blit(lives_text, (lives_x, 35))
        
        # Draw life indicators (small circles) - positioned right after "Lives:" text
        lives_text_width = lives_text.get_width()
        life_start_x = lives_x + lives_text_width + 5
        for i in range(pacman.lives):
            life_x = life_start_x + i * 12
            # Make sure we don't overflow
            if life_x + 6 < screen_width - 20:
                life_color = (255, 100, 100) if pacman.lives <= 1 else (255, 200, 100) if pacman.lives == 2 else (100, 255, 100)
                pygame.draw.circle(screen, life_color, (life_x, 47), 5)
        
        return tile
