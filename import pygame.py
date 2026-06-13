import pygame
import random
import time
from PIL import Image, ImageDraw
pygame.init()

WIDTH, HEIGHT = 600, 600
ROWS, COLS = 10, 10
CELL_SIZE = WIDTH // COLS
BACKGROUND_COLOR = (30, 30, 30)
PLAYER_COLOR = (0, 255, 0)
EXIT_COLOR = (255, 0, 0)
WALL_COLOR = (0, 0, 255)
MOVING_BLOCK_COLOR = (255, 255, 0)  
TEXT_COLOR = (255, 255, 255)
FONT = pygame.font.SysFont("comicsans", 24)

win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Escape the Maze with Moving Obstacle")

class GameObject:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Player(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y)
        raw_image = pygame.image.load(r"D:\Escape\assets\King-Nasir.jpg").convert_alpha()
        self.image = pygame.transform.scale(raw_image, (CELL_SIZE, CELL_SIZE))

    def draw(self, win):
        win.blit(self.image, (self.x * CELL_SIZE, self.y * CELL_SIZE))

    def move(self, dx, dy, maze):
        if 0 <= self.x + dx < COLS and 0 <= self.y + dy < ROWS:
            if maze[self.y + dy][self.x + dx] != 1:
                self.x += dx
                self.y += dy

class MovingObstacle(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.direction = random.choice([(1, 0), (0, 1), (-1, 0), (0, -1)])
        opp_raw = pygame.image.load(r"D:\Escape\assets\mib.jpg").convert_alpha()
        self.opp_image = pygame.transform.scale(opp_raw, (CELL_SIZE, CELL_SIZE))
    def move(self, maze):
        nx, ny = self.x + self.direction[0], self.y + self.direction[1]
        if 0 <= nx < COLS and 0 <= ny < ROWS and maze[ny][nx] != 1:
            self.x, self.y = nx, ny
        else:
            self.direction = random.choice([(1, 0), (0, 1), (-1, 0), (0, -1)])

    def draw(self, win):
        win.blit(self.opp_image, (self.x * CELL_SIZE, self.y * CELL_SIZE))

class MazeGame:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.maze = self.generate_maze()
        self.player = Player(0, 0)
        self.exit = (cols - 1, rows - 1)
        self.obstacle = MovingObstacle(random.randint(1, cols - 2), random.randint(1, rows - 2))
        self.start_time = time.time()
        self.time_limit = 60
        exit_raw = pygame.image.load(r"D:\Escape\assets\Ngawi.jpg").convert_alpha()
        self.exit_image = pygame.transform.scale(exit_raw, (CELL_SIZE, CELL_SIZE))

    def generate_maze(self):
        maze = [[0 if random.random() > 0.3 else 1 for _ in range(self.cols)] for _ in range(self.rows)]
        maze[0][0] = 0
        maze[self.rows - 1][self.cols - 1] = 0
        for i in range(self.rows):
            maze[i][0] = 0
            maze[self.rows - 1][i] = 0
        return maze

    def draw(self, win):
        win.fill(BACKGROUND_COLOR)
        for y in range(self.rows):
            for x in range(self.cols):
                if self.maze[y][x] == 1:
                    pygame.draw.rect(win, WALL_COLOR, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        self.player.draw(win)
        self.obstacle.draw(win)
        win.blit(self.exit_image, (self.exit[0] * CELL_SIZE, self.exit[1] * CELL_SIZE))
        elapsed_time = int(time.time() - self.start_time)
        time_left = max(0, self.time_limit - elapsed_time)
        time_text = FONT.render(f"Time Left: {time_left}s", True, TEXT_COLOR)
        win.blit(time_text, (10, 10))
        
        pygame.display.update()

    def update(self):
        self.obstacle.move(self.maze)
        
        if (self.player.x, self.player.y) == (self.obstacle.x, self.obstacle.y):
            return True  
        
        return (self.player.x, self.player.y) == self.exit or time.time() - self.start_time > self.time_limit

def main():
    game = MazeGame(ROWS, COLS)
    clock = pygame.time.Clock()
    run = True

    while run:
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    game.player.move(-1, 0, game.maze)
                elif event.key == pygame.K_RIGHT:
                    game.player.move(1, 0, game.maze)
                elif event.key == pygame.K_UP:
                    game.player.move(0, -1, game.maze)
                elif event.key == pygame.K_DOWN:
                    game.player.move(0, 1, game.maze)

        game.draw(win)
        if game.update():

            if (game.player.x, game.player.y) == game.exit:
                msg = "King-Nasir Escaped!"
                raw_bg = pygame.image.load(r"D:\Escape\assets\King-Nasir.jpg").convert()
            else:
                msg = "King-Nasir get RAILEDD!!!"
                raw_bg = pygame.image.load(r"D:\Escape\assets\mib.jpg").convert()
            full_screen_bg = pygame.transform.scale(raw_bg, (WIDTH, HEIGHT))
            
            win.blit(full_screen_bg, (0, 0))

            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(150) 
            overlay.fill((0, 0, 0))
            win.blit(overlay, (0, 0))
            finish_text = FONT.render(msg, True, TEXT_COLOR)
            text_x = WIDTH // 2 - finish_text.get_width() // 2
            text_y = HEIGHT // 2 - finish_text.get_height() // 2
            win.blit(finish_text, (text_x, text_y))


            pygame.display.update()
            pygame.time.delay(3000) 
            

            game = MazeGame(ROWS, COLS)

    pygame.quit()
if __name__ == "__main__":
    main()