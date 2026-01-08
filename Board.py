class Board:
    
    def __init__(self):
        self.board =[' ',' ',' ',' ',' ',' ',' ',' ',' ',' ']
    def print_board(self):
        print(" %c | %c | %c " % (self.board[1],self.board[2],self.board[3]))
        print("___|___|___")
        print(" %c | %c | %c " % (self.board[4],self.board[5],self.board[6]))
        print("___|___|___")
        print(" %c | %c | %c " % (self.board[7],self.board[8],self.board[9]))
        print("   |   |   ")

    def _is_valid_move(self, position):
        if self.board[position] is " ":
            return True
        return False

    def change_board(self, position, type):
        if self._is_valid_move(position):
            return None

    def is_winner(self, player):
        if self.board[1] == player.type and self.board[2] == player.type and self.board[3] == player.type or \
        self.board[4] == player.type and self.board[5] == player.type and self.board[6] == player.type or \
        self.board[7] == player.type and self.board[8] == player.type and self.board[9] == player.type or \
        self.board[1] == player.type and self.board[4] == player.type and self.board[7] == player.type or \
        self.board[2] == player.type and self.board[5] == player.type and self.board[8] == player.type or \
        self.board[3] == player.type and self.board[6] == player.type and self.board[9] == player.type or \
        self.board[1] == player.type and self.board[5] == player.type and self.board[9] == player.type or \
        self.board[7] == player.type and self.board[5] == player.type and self.board[3] == player.type:
            return True
        return False
    def get_free_positions(self):
        moves = []
        for i,v in enumerate(self.board):
            if v==' ':
                moves.append(i)
        return moves
