import pygame
import sys
import Player

WIDTH, HEIGHT = 600, 700 
BOARD_OFFSET_Y = 80       
BOARD_SIZE = 600

BG_COLOR = (235, 245, 255)           
GRID_PAPER_COLOR = (220, 235, 250)   
BOARD_LINE_COLOR = (255, 190, 140)   
BOARD = (40, 40, 40)

TITLE_TEXT_COLOR = (45, 85, 120)     
BUTTON_TEXT_COLOR = (60, 100, 140)   
STATUS_TEXT_COLOR = (50, 70, 90)     

BTN_COLOR = (255, 255, 255)          
BTN_HOVER_COLOR = (210, 235, 250)    

X_COLOR = (70, 130, 180)             
O_COLOR = (255, 120, 120)             

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tic Tac Toe Ultimate')


font_title = pygame.font.SysFont('arial', 50, bold=True)
font_subtitle = pygame.font.SysFont('arial', 30, bold=False)
font_btn = pygame.font.SysFont('arial', 25, bold=True)
font_status = pygame.font.SysFont('arial', 28, bold=True)
font_result = pygame.font.SysFont('arial', 50, bold=True)

class PygameGame:
    def __init__(self):
        self.state = "START_MENU" 
        self.N = 3               
        self.current_difficulty = None
        self.recalc_geometry()

        center_x = WIDTH // 2
        center_y = HEIGHT // 2

        self.btn_start = pygame.Rect(center_x - 100, center_y, 200, 60)

        self.btn_3x3 = pygame.Rect(center_x - 100, center_y - 80, 200, 50)
        self.btn_4x4 = pygame.Rect(center_x - 100, center_y, 200, 50)
        self.btn_5x5 = pygame.Rect(center_x - 100, center_y + 80, 200, 50)

        self.btn_easy = pygame.Rect(center_x - 100, center_y - 80, 200, 50)
        self.btn_med = pygame.Rect(center_x - 100, center_y, 200, 50)
        self.btn_hard = pygame.Rect(center_x - 100, center_y + 80, 200, 50)

        self.btn_undo = pygame.Rect(center_x - 50, HEIGHT - 60, 100, 40)
        self.btn_again = pygame.Rect(center_x - 160, center_y + 20, 140, 50)
        self.btn_menu = pygame.Rect(center_x + 20, center_y + 20, 140, 50)
        
        self.reset_game_logic()

    def recalc_geometry(self):
        self.SQUARE_SIZE = BOARD_SIZE // self.N
        self.SPACE = self.SQUARE_SIZE // 4

    def reset_game_logic(self):
        self.board = [' ' for _ in range(self.N * self.N)]
        self.lastmoves = []
        self.winner = None
        self.game_over = False
        self.human_marker = 'X'
        self.ai_marker = 'O'
        self.ai = None 
        self.status_msg = "YOUR TURN (X)"

    def draw_paper_background(self):
        screen.fill(BG_COLOR)
        cell_size = 40
        for x in range(0, WIDTH, cell_size):
            pygame.draw.line(screen, GRID_PAPER_COLOR, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, cell_size):
            pygame.draw.line(screen, GRID_PAPER_COLOR, (0, y), (WIDTH, y), 1)

    def draw_button(self, rect, text, bg_color=BTN_COLOR):
        shadow_rect = pygame.Rect(rect.x + 4, rect.y + 4, rect.width, rect.height)
        pygame.draw.rect(screen, (200, 200, 200), shadow_rect, border_radius=10)
        
        mouse_pos = pygame.mouse.get_pos()
        color = BTN_HOVER_COLOR if rect.collidepoint(mouse_pos) else bg_color
        
        pygame.draw.rect(screen, color, rect, border_radius=10)
        pygame.draw.rect(screen, BUTTON_TEXT_COLOR, rect, 2, border_radius=10)
        
        txt_surf = font_btn.render(text, True, BUTTON_TEXT_COLOR)
        txt_rect = txt_surf.get_rect(center=rect.center)
        screen.blit(txt_surf, txt_rect)

    def draw_start_menu(self):
        self.draw_paper_background()
        title_surf = font_title.render("TIC TAC TOE", True, TITLE_TEXT_COLOR)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 3))
        underline = pygame.Rect(title_rect.left, title_rect.bottom + 5, title_rect.width, 5)
        pygame.draw.rect(screen, BOARD_LINE_COLOR, underline)
        screen.blit(title_surf, title_rect)
        self.draw_button(self.btn_start, "START GAME")

    def draw_size_menu(self):
        self.draw_paper_background()
        title = font_title.render("SELECT BOARD SIZE", True, TITLE_TEXT_COLOR)
        rect = title.get_rect(center=(WIDTH // 2, HEIGHT // 4))
        underline_rect = pygame.Rect(rect.left, rect.bottom + 5, rect.width, 4)
        pygame.draw.rect(screen, BOARD, underline_rect)
        screen.blit(title, rect)
        
        self.draw_button(self.btn_3x3, "3 x 3")
        self.draw_button(self.btn_4x4, "4 x 4")
        self.draw_button(self.btn_5x5, "5 x 5")

    def draw_difficulty_menu(self):
        self.draw_paper_background()
        sub = font_subtitle.render(f"Size: {self.N}x{self.N}", True, BOARD)
        sub_rect = sub.get_rect(center=(WIDTH // 2, HEIGHT // 7))
        screen.blit(sub, sub_rect)
        title = font_title.render("SELECT DIFFICULTY", True, TITLE_TEXT_COLOR)
        rect = title.get_rect(center=(WIDTH // 2, HEIGHT // 5 + 35))
        screen.blit(title, rect)
        self.draw_button(self.btn_easy, "EASY", (200, 255, 200))
        self.draw_button(self.btn_med, "MEDIUM", (255, 255, 200))
        self.draw_button(self.btn_hard, "HARD", (255, 200, 200))
        back_text = font_btn.render("<< Back", True, BUTTON_TEXT_COLOR)
        screen.blit(back_text, (20, 20))

    def draw_game_screen(self):
        self.draw_paper_background()
        header_rect = pygame.Rect(0, 0, WIDTH, BOARD_OFFSET_Y)
        pygame.draw.rect(screen, (225, 235, 245), header_rect)
        pygame.draw.line(screen, BOARD_LINE_COLOR, (0, BOARD_OFFSET_Y), (WIDTH, BOARD_OFFSET_Y), 2)
        text_surf = font_status.render(self.status_msg, True, STATUS_TEXT_COLOR)
        text_rect = text_surf.get_rect(center=(WIDTH // 2, BOARD_OFFSET_Y // 2))
        screen.blit(text_surf, text_rect)

        grid_thickness = max(2, 5 - (self.N - 3))

        for i in range(1, self.N):
            y = i * self.SQUARE_SIZE + BOARD_OFFSET_Y
            pygame.draw.line(screen, BOARD_LINE_COLOR, (15, y), (WIDTH - 15, y), grid_thickness) 
            x = i * self.SQUARE_SIZE
            pygame.draw.line(screen, BOARD_LINE_COLOR, (x, BOARD_OFFSET_Y + 15), (x, BOARD_SIZE + BOARD_OFFSET_Y - 15), grid_thickness)

        for i in range(len(self.board)):
                if self.board[i] != ' ':
                    row, col = i // self.N, i % self.N
                    cx = col * self.SQUARE_SIZE + self.SQUARE_SIZE // 2
                    cy = row * self.SQUARE_SIZE + self.SQUARE_SIZE // 2 + BOARD_OFFSET_Y

                thickness = max(2, self.SQUARE_SIZE // 12) 

                dynamic_space = self.SQUARE_SIZE // 4 

                if self.board[i] == 'X':

                    s1 = (col * self.SQUARE_SIZE + dynamic_space, row * self.SQUARE_SIZE + dynamic_space + BOARD_OFFSET_Y)
                    e1 = (col * self.SQUARE_SIZE + self.SQUARE_SIZE - dynamic_space, row * self.SQUARE_SIZE + self.SQUARE_SIZE - dynamic_space + BOARD_OFFSET_Y)
                    pygame.draw.line(screen, X_COLOR, s1, e1, thickness) 
                    
                    s2 = (col * self.SQUARE_SIZE + dynamic_space, row * self.SQUARE_SIZE + self.SQUARE_SIZE - dynamic_space + BOARD_OFFSET_Y)
                    e2 = (col * self.SQUARE_SIZE + self.SQUARE_SIZE - dynamic_space, row * self.SQUARE_SIZE + dynamic_space + BOARD_OFFSET_Y)
                    pygame.draw.line(screen, X_COLOR, s2, e2, thickness) 
                    
                elif self.board[i] == 'O':
                    radius = (self.SQUARE_SIZE - dynamic_space * 2) // 2
                    pygame.draw.circle(screen, O_COLOR, (cx, cy), int(radius), thickness) 

        if len(self.lastmoves) >= 2 and self.state == "PLAYING":
            self.draw_button(self.btn_undo, "UNDO")

    def draw_gameover_screen(self):
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((255, 255, 255))
        screen.blit(overlay, (0, 0))
        msg = "DRAW!"
        color = TITLE_TEXT_COLOR
        if self.winner == self.human_marker: msg = "YOU WIN!"; color = X_COLOR
        elif self.winner == self.ai_marker: msg = "GAME OVER!"; color = O_COLOR
        txt_surf = font_result.render(msg, True, color)
        txt_rect = txt_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 80))
        screen.blit(txt_surf, txt_rect)
        self.draw_button(self.btn_again, "PLAY AGAIN")
        self.draw_button(self.btn_menu, "MAIN MENU")

    def set_board_size(self, n):
        self.N = n
        self.recalc_geometry()
        self.reset_game_logic()
        self.state = "DIFF_MENU"
    def get_free_positions(self):
        return [i for i, v in enumerate(self.board) if v == ' ']

    def mark(self, marker, pos):
        self.board[pos] = marker
        self.lastmoves.append(pos)
    
    def revert_last_move(self):
        if self.lastmoves:
            pos = self.lastmoves.pop() 
            self.board[pos] = ' '      
            self.winner = None        
            self.game_over = False

    def start_game(self, diff):
        self.current_difficulty = diff 
        self.reset_game_logic()
        self.ai = Player.AI(self.ai_marker, difficulty=diff) 
        self.status_msg = f"MODE: {diff.upper()} (X)"
        self.state = "PLAYING"


    def undo_move(self):
        if len(self.lastmoves) >= 2:
            for _ in range(2):
                if self.lastmoves:
                    self.board[self.lastmoves.pop()] = ' '
            self.game_over = False
            self.winner = None
            self.status_msg = "YOUR TURN (X)"

    def is_gameover(self):
        WIN_LEN = 4 if self.N >= 5 else self.N
        for r in range(self.N):
            for c in range(self.N):
                marker = self.board[r * self.N + c]
                if marker == ' ': continue
                if c <= self.N - WIN_LEN and all(self.board[r * self.N + (c + k)] == marker for k in range(WIN_LEN)):
                    self.winner = marker; return True
                if r <= self.N - WIN_LEN and all(self.board[(r + k) * self.N + c] == marker for k in range(WIN_LEN)):
                    self.winner = marker; return True
                if c <= self.N - WIN_LEN and r <= self.N - WIN_LEN and all(self.board[(r + k) * self.N + (c + k)] == marker for k in range(WIN_LEN)):
                    self.winner = marker; return True
                if c >= WIN_LEN - 1 and r <= self.N - WIN_LEN and all(self.board[(r + k) * self.N + (c - k)] == marker for k in range(WIN_LEN)):
                    self.winner = marker; return True
        if ' ' not in self.board:
            self.winner = ' '; return True
        return False

    def check_result(self):
        if self.is_gameover(): self.game_over = True; return True
        return False

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: 
                    running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = event.pos

                    if self.state == "START_MENU":
                        if self.btn_start.collidepoint((mx, my)):
                            self.state = "SIZE_MENU"
                    
                    elif self.state == "SIZE_MENU":
                        if self.btn_3x3.collidepoint((mx, my)): self.set_board_size(3)
                        elif self.btn_4x4.collidepoint((mx, my)): self.set_board_size(4)
                        elif self.btn_5x5.collidepoint((mx, my)): self.set_board_size(5)

                    elif self.state == "DIFF_MENU":
                        if 20 <= mx <= 120 and 20 <= my <= 50: 
                            self.state = "SIZE_MENU"
                        elif self.btn_easy.collidepoint((mx, my)): self.start_game("Easy")
                        elif self.btn_med.collidepoint((mx, my)): self.start_game("Medium")
                        elif self.btn_hard.collidepoint((mx, my)): self.start_game("Hard")
                    
                    elif self.state == "PLAYING":
                        if self.btn_undo.collidepoint((mx, my)): 
                            self.undo_move()
                            continue 

                        if BOARD_OFFSET_Y <= my <= BOARD_SIZE + BOARD_OFFSET_Y and 0 <= mx <= WIDTH:
                            col = mx // self.SQUARE_SIZE
                            row = (my - BOARD_OFFSET_Y) // self.SQUARE_SIZE

                            if 0 <= col < self.N and 0 <= row < self.N:
                                idx = row * self.N + col
                                if self.board[idx] == ' ' and not self.game_over:
                                    self.mark(self.human_marker, idx)
                                    
                                    if self.check_result(): 
                                        self.state = "GAMEOVER"
                                    else:
                                        self.status_msg = "AI IS THINKING..."
                                        self.draw_game_screen()
                                        pygame.display.update()
                                        
                                        pygame.time.wait(250)
                                        self.ai.move(self)
                                        
                                        if self.check_result(): 
                                            self.state = "GAMEOVER"
                                        else: 
                                            self.status_msg = f"TURN: X ({self.current_difficulty})"

                    elif self.state == "GAMEOVER":
                        if self.btn_again.collidepoint((mx, my)): 
                            self.start_game(self.current_difficulty)
                        elif self.btn_menu.collidepoint((mx, my)): 
                            self.state = "START_MENU"

            if self.state == "START_MENU": self.draw_start_menu()
            elif self.state == "SIZE_MENU": self.draw_size_menu()
            elif self.state == "DIFF_MENU": self.draw_difficulty_menu()
            elif self.state == "PLAYING": self.draw_game_screen()
            elif self.state == "GAMEOVER": 
                self.draw_game_screen()
                self.draw_gameover_screen()

            pygame.display.update()
            
        pygame.quit()
        sys.exit()
if __name__ == "__main__":
    game = PygameGame()
    game.run()