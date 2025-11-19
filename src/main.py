import pygame
import os
import sys

# Add parent directory to path to allow imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from src.maze import Maze
    from src.pacman_agent import PacmanAgent
    from src.ghosts import Ghost
except ImportError:
    from maze import Maze
    from pacman_agent import PacmanAgent
    from ghosts import Ghost

# Level configurations
LEVEL_CONFIGS = {
    1: {
        'ghost_count': 2,
        'ghost_speed': 18,  # Higher = slower
        'pacman_speed': 8,
        'ghost_start_positions': [(4, 7), (7, 7)],
        'description': 'Easy - 2 Ghosts'
    },
   2: {
        'ghost_count': 3,
        'ghost_speed': 15,
        'pacman_speed': 10,
        'ghost_start_positions': [(3, 13), (7, 13), (11, 13)],
        'description': 'Medium - 3 Ghosts'
    },
   3: {
        'ghost_count': 4,
        'ghost_speed': 12,
        'pacman_speed': 12,
        'ghost_start_positions': [(3, 13), (7, 13), (11, 13), (11, 11)],
        'description': 'Hard - 3 Ghosts'
    }
}

def initialize_level(level, maze_file):
    """Initialize game state for a specific level"""
    config = LEVEL_CONFIGS[level]
    maze = Maze(maze_file)
    
    algorithm = 'astar'
    pacman = PacmanAgent(maze, algorithm=algorithm, start_pos=(1, 1))
    
    ghost_colors = [(255, 0, 0), (255, 165, 0), (255, 192, 203), (0, 255, 255)]
    ghosts = []
    
    # Create exactly ghost_count ghosts
    for i in range(config['ghost_count']):
        # Ensure we have enough colors and positions
        color = ghost_colors[i] if i < len(ghost_colors) else (255, 0, 0)
        position = config['ghost_start_positions'][i] if i < len(config['ghost_start_positions']) else (1, 1)
        ghost = Ghost(maze, position, color=color, chase_mode=True)
        ghosts.append(ghost)
    
    return maze, pacman, ghosts, config, algorithm

def main():
    pygame.init()
    
    # Calculate screen size based on maze
    tile_size = 30
    maze_file = os.path.join(project_root, "maze_layout.txt")
    
    # Read maze dimensions
    with open(maze_file, "r") as f:
        lines = f.readlines()
        maze_rows = len(lines)
        maze_cols = len(lines[0].strip().split())
    
    screen_width = max(600, maze_cols * tile_size)
    screen_height = maze_rows * tile_size + 65 + 60  # UI panel (65) + maze + bottom controls (60)
    
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Automated PACMAN AI - AI Course Project")
    
    # Initialize game
    current_level = 1
    maze, pacman, ghosts, config, algorithm = initialize_level(current_level, maze_file)
    
    running = True
    clock = pygame.time.Clock()
    move_counter = 0
    game_state = "playing"  # "playing", "won", "lost", "level_complete"
    manual_mode = False  # Human play mode
    level_complete_timer = 0  # Timer for level progression
    
    # Control game speed
    pacman_move_delay = config['pacman_speed']
    ghost_move_delay = config['ghost_speed']
    
    # For human control
    keys_pressed = set()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                # Algorithm switching (only in AI mode)
                if event.key == pygame.K_1 and not manual_mode:
                    algorithm = 'astar'
                    pacman.set_algorithm('astar')
                elif event.key == pygame.K_2 and not manual_mode:
                    algorithm = 'bfs'
                    pacman.set_algorithm('bfs')
                elif event.key == pygame.K_3 and not manual_mode:
                    algorithm = 'dfs'
                    pacman.set_algorithm('dfs')
                
                # Toggle manual/AI mode
                elif event.key == pygame.K_m or event.key == pygame.K_h:
                    manual_mode = not manual_mode
                    pacman.set_manual_mode(manual_mode)
                
                # Human controls (arrow keys)
                elif event.key == pygame.K_UP:
                    keys_pressed.add('up')
                elif event.key == pygame.K_DOWN:
                    keys_pressed.add('down')
                elif event.key == pygame.K_LEFT:
                    keys_pressed.add('left')
                elif event.key == pygame.K_RIGHT:
                    keys_pressed.add('right')
                
                # Level selection
                elif event.key == pygame.K_l:
                    # Cycle through levels
                    current_level = (current_level % 3) + 1
                    maze, pacman, ghosts, config, algorithm = initialize_level(current_level, maze_file)
                    pacman.set_manual_mode(manual_mode)
                    game_state = "playing"
                    move_counter = 0
                    level_complete_timer = 0
                    pacman_move_delay = config['pacman_speed']
                    ghost_move_delay = config['ghost_speed']
                
                # Restart
                elif event.key == pygame.K_r:
                    maze, pacman, ghosts, config, algorithm = initialize_level(current_level, maze_file)
                    pacman.set_manual_mode(manual_mode)
                    game_state = "playing"
                    move_counter = 0
                    level_complete_timer = 0
            
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_UP:
                    keys_pressed.discard('up')
                elif event.key == pygame.K_DOWN:
                    keys_pressed.discard('down')
                elif event.key == pygame.K_LEFT:
                    keys_pressed.discard('left')
                elif event.key == pygame.K_RIGHT:
                    keys_pressed.discard('right')
        
        if game_state == "playing":
            move_counter += 1
            
            # Human control mode
            if manual_mode and keys_pressed:
                direction = None
                if 'up' in keys_pressed:
                    direction = (-1, 0)
                elif 'down' in keys_pressed:
                    direction = (1, 0)
                elif 'left' in keys_pressed:
                    direction = (0, -1)
                elif 'right' in keys_pressed:
                    direction = (0, 1)
                
                if direction:
                    pacman.move(ghosts, direction)
                    
                    # Check for pellet collection and win condition
                    if not maze.has_pellets():
                        if current_level < 3:
                            game_state = "level_complete"
                            level_complete_timer = 0  # Start timer
                        else:
                            game_state = "won"
            
            # AI mode: Move Pacman periodically
            elif not manual_mode:
                if move_counter % pacman_move_delay == 0:
                    pacman.move(ghosts)
                    
                    # Check for pellet collection and win condition
                    if not maze.has_pellets():
                        if current_level < 3:
                            game_state = "level_complete"
                            level_complete_timer = 0  # Start timer
                        else:
                            game_state = "won"
            
            # Move Ghosts periodically
            if move_counter % ghost_move_delay == 0:
                for ghost in ghosts:
                    ghost.move(pacman.pos)
            
            # Check for collision with ghosts
            if pacman.check_collision_with_ghosts(ghosts):
                if pacman.lives > 0:
                    pacman.lives -= 1
                if pacman.lives <= 0:
                    game_state = "lost"
                else:
                    # Reset Pacman position
                    pacman.pos = (1, 1)
                    pacman.path = []
                    pacman.path_index = 0
        
        # Handle level progression
        elif game_state == "level_complete":
            level_complete_timer += 1
            # Auto-advance to next level after 3 seconds (180 frames at 60 FPS)
            if level_complete_timer >= 180:
                current_level += 1
                maze, pacman, ghosts, config, algorithm = initialize_level(current_level, maze_file)
                pacman.set_manual_mode(manual_mode)
                game_state = "playing"
                move_counter = 0
                level_complete_timer = 0  # Reset timer
                pacman_move_delay = config['pacman_speed']
                ghost_move_delay = config['ghost_speed']
        
        # Draw everything
        # Include current position in path visualization for complete trajectory
        if pacman.path and not manual_mode:
            path_to_show = [pacman.pos] + pacman.path
        else:
            path_to_show = None
        algorithm_name = "MANUAL" if manual_mode else algorithm.upper()
        maze.draw(screen, pacman, ghosts=ghosts, path=path_to_show, algorithm_name=algorithm_name)
        
        # Draw level and mode info with better styling (right side, responsive)
        font = pygame.font.Font(None, 24)
        font_bold = pygame.font.Font(None, 26)
        
        screen_width = screen.get_width()
        right_margin = 10
        spacing = 15  # Spacing between elements
        
        # Prepare all text surfaces
        level_colors = [(100, 200, 255), (255, 200, 100), (255, 100, 100)]
        level_color = level_colors[min(current_level - 1, 2)]
        level_text = font_bold.render(f"Level {current_level}", True, level_color)
        desc_text = font.render(config['description'], True, (200, 200, 200))
        mode_color = (100, 255, 255) if manual_mode else (100, 255, 100)
        mode_text = font_bold.render(f"{'HUMAN' if manual_mode else 'AI'} MODE", True, mode_color)
        ghost_text = font.render(f"Ghosts: {len(ghosts)}", True, (255, 150, 150))
        
        # Layout: Top row - Mode (left) and Level (right), Bottom row - Ghosts (left) and Description (right)
        # Top row (y=10)
        level_x = screen_width - level_text.get_width() - right_margin
        mode_x = level_x - mode_text.get_width() - spacing
        screen.blit(mode_text, (mode_x, 10))
        screen.blit(level_text, (level_x, 10))
        
        # Bottom row (y=35)
        desc_x = screen_width - desc_text.get_width() - right_margin
        ghost_x = desc_x - ghost_text.get_width() - spacing
        screen.blit(ghost_text, (ghost_x, 35))
        screen.blit(desc_text, (desc_x, 35))
        
        # Draw game state messages with better visuals
        if game_state == "won":
            # Semi-transparent overlay
            overlay = pygame.Surface((screen_width, screen_height))
            overlay.set_alpha(180)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            font_large = pygame.font.Font(None, 56)
            text = font_large.render("YOU WON ALL LEVELS!", True, (0, 255, 0))
            text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2 - 20))
            screen.blit(text, text_rect)
            
            font_small = pygame.font.Font(None, 28)
            score_final = font_small.render(f"Final Score: {pacman.score}", True, (255, 215, 0))
            score_rect = score_final.get_rect(center=(screen_width // 2, screen_height // 2 + 20))
            screen.blit(score_final, score_rect)
            
            restart_text = font_small.render("Press R to restart", True, (255, 255, 255))
            restart_rect = restart_text.get_rect(center=(screen_width // 2, screen_height // 2 + 50))
            screen.blit(restart_text, restart_rect)
        
        elif game_state == "level_complete":
            # Semi-transparent overlay
            overlay = pygame.Surface((screen_width, screen_height))
            overlay.set_alpha(150)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            font_large = pygame.font.Font(None, 56)
            text = font_large.render(f"LEVEL {current_level} COMPLETE!", True, (0, 255, 255))
            text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2 - 20))
            screen.blit(text, text_rect)
            
            font_small = pygame.font.Font(None, 28)
            # Show countdown
            time_left = max(0, (180 - level_complete_timer) // 60 + 1)
            next_text = font_small.render(f"Advancing to Level {current_level + 1} in {time_left}...", True, (255, 255, 255))
            next_rect = next_text.get_rect(center=(screen_width // 2, screen_height // 2 + 20))
            screen.blit(next_text, next_rect)
        
        elif game_state == "lost":
            # Semi-transparent overlay
            overlay = pygame.Surface((screen_width, screen_height))
            overlay.set_alpha(200)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            font_large = pygame.font.Font(None, 56)
            text = font_large.render("GAME OVER", True, (255, 0, 0))
            text_rect = text.get_rect(center=(screen_width // 2, screen_height // 2 - 20))
            screen.blit(text, text_rect)
            
            font_small = pygame.font.Font(None, 28)
            final_score = font_small.render(f"Final Score: {pacman.score}", True, (255, 255, 255))
            score_rect = final_score.get_rect(center=(screen_width // 2, screen_height // 2 + 10))
            screen.blit(final_score, score_rect)
            
            restart_text = font_small.render("Press R to restart", True, (255, 255, 255))
            restart_rect = restart_text.get_rect(center=(screen_width // 2, screen_height // 2 + 40))
            screen.blit(restart_text, restart_rect)
        
        # Draw controls hint
        font_small = pygame.font.Font(None, 18)
        if manual_mode:
            controls = [
                "Controls: Arrow Keys=Move, M/H=Toggle AI, L=Change Level, R=Restart"
            ]
        else:
            controls = [
                "Controls: 1=A*, 2=BFS, 3=DFS, M/H=Human Mode, L=Level, R=Restart"
            ]
        for i, control in enumerate(controls):
            control_text = font_small.render(control, True, (200, 200, 200))
            screen.blit(control_text, (10, screen_height - 30 + i * 20))
        
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
