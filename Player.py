import random
import math

class Human:
    def __init__(self, marker):
        self.marker = marker
        self.type = 'H'
    
    def move(self, gameinstance):
        pass 
         
class AI:
    def __init__(self, marker, difficulty="Hard"):
        self.marker = marker
        self.type = 'C'
        self.difficulty = difficulty 
        self.opponentmarker = 'O' if self.marker == 'X' else 'X'

    def move(self, gameinstance):
        available_moves = gameinstance.get_free_positions()
        if not available_moves:
            return
      
        board_size = len(gameinstance.board)
        is_3x3 = board_size == 9 

        skill_check = 1.0   
        max_depth = 4       

        if self.difficulty == "Easy":            
            skill_check = 0.15
            max_depth = 1 
        
        elif self.difficulty == "Medium":
            skill_check = 0.6
            max_depth = 2 if is_3x3 else 2 
            
        else: 
            skill_check = 1.0 
            max_depth = 9 if is_3x3 else 5
        
        if random.random() < skill_check:
           
            move_position, _ = self.maximized_move(
                gameinstance, 
                depth=0, 
                max_depth=max_depth, 
                alpha=-math.inf, 
                beta=math.inf,
                use_heuristic=True
            )
            
            if move_position is None:
                move_position = random.choice(available_moves)
            print(f"AI ({self.difficulty}) played SMART at {move_position}")
        else:
            
            move_position = random.choice(available_moves)
            print(f"AI ({self.difficulty}) played RANDOM at {move_position}")
        
        gameinstance.mark(self.marker, move_position)

    def maximized_move(self, gameinstance, depth, max_depth, alpha, beta, use_heuristic):
        if gameinstance.is_gameover():
            return None, self.get_score(gameinstance)
        
        if depth >= max_depth:
            score = self.evaluate_board_heuristic(gameinstance)
            return None, score

        bestscore = -math.inf
        bestmove = None
        
        moves = gameinstance.get_free_positions()
    
        random.shuffle(moves) 

        for m in moves:
            gameinstance.mark(self.marker, m)
            _, score = self.minimized_move(gameinstance, depth + 1, max_depth, alpha, beta, use_heuristic)
            gameinstance.revert_last_move()
            
            if score > bestscore:
                bestscore = score
                bestmove = m
            
            alpha = max(alpha, score)
            if beta <= alpha: break 
                
        return bestmove, bestscore

    def minimized_move(self, gameinstance, depth, max_depth, alpha, beta, use_heuristic):
        if gameinstance.is_gameover():
            return None, self.get_score(gameinstance)

        if depth >= max_depth:
            score = self.evaluate_board_heuristic(gameinstance)
            return None, score

        bestscore = math.inf
        bestmove = None
        
        moves = gameinstance.get_free_positions()
        random.shuffle(moves)

        for m in moves:
            gameinstance.mark(self.opponentmarker, m)
            _, score = self.maximized_move(gameinstance, depth + 1, max_depth, alpha, beta, use_heuristic)
            gameinstance.revert_last_move()
            
            if score < bestscore:
                bestscore = score
                bestmove = m
            
            beta = min(beta, score)
            if beta <= alpha: break
                
        return bestmove, bestscore

    def get_score(self, gameinstance):
        if gameinstance.winner == self.marker: return 100000 
        if gameinstance.winner == self.opponentmarker: return -100000
        return 0

    def evaluate_board_heuristic(self, gameinstance):
        score = 0
        board = gameinstance.board
        N = int(math.sqrt(len(board)))
        WIN_LEN = 4 if N >= 5 else N 
        
        def evaluate_window(window):
            my_count = window.count(self.marker)
            opp_count = window.count(self.opponentmarker)
            empty_count = window.count(' ')
            
            w_score = 0
            if my_count == WIN_LEN: w_score += 10000
            elif my_count == WIN_LEN - 1 and empty_count == 1: w_score += 100
            elif my_count == WIN_LEN - 2 and empty_count == 2: w_score += 10
            

            if opp_count == WIN_LEN - 1 and empty_count == 1: w_score -= 9000 
            elif opp_count == WIN_LEN - 2 and empty_count == 2: w_score -= 100
            
            return w_score

        for r in range(N):
            row_array = [board[r*N + c] for c in range(N)]
            for c in range(N - WIN_LEN + 1):
                score += evaluate_window(row_array[c : c + WIN_LEN])

        for c in range(N):
            col_array = [board[r*N + c] for r in range(N)]
            for r in range(N - WIN_LEN + 1):
                score += evaluate_window(col_array[r : r + WIN_LEN])

        for r in range(N - WIN_LEN + 1):
            for c in range(N - WIN_LEN + 1):
                window = [board[(r+k)*N + (c+k)] for k in range(WIN_LEN)]
                score += evaluate_window(window)

        for r in range(N - WIN_LEN + 1):
            for c in range(WIN_LEN - 1, N):
                window = [board[(r+k)*N + (c-k)] for k in range(WIN_LEN)]
                score += evaluate_window(window)

        return score

class Dummy:
    def __init__(self, marker):
        self.marker = marker
        self.type = 'D'
    def move(self, gameinstance):
        pass