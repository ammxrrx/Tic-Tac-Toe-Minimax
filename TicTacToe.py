import math
class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.winner = None
    def print_board(self):
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')
        print()
    def get_available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    def has_empty_squares(self):
        return ' ' in self.board
    def make_move(self, square, letter):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.check_win(square, letter):
                self.winner = letter
            return True
        return False
    def check_win(self, square, letter):
        # Row check
        row_ind = math.floor(square / 3)
        row = self.board[row_ind*3:(row_ind+1)*3]
        if all([s == letter for s in row]): return True
        # Col check
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([s == letter for s in column]): return True
        # Diagonal check
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([s == letter for s in diagonal1]): return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([s == letter for s in diagonal2]): return True
        return False
class MinimaxAgent:
    def __init__(self, letter, is_max):
        self.letter = letter
        self.is_max = is_max
    def get_best_move(self, game):
        # Optimal opening return kardi faltu computations se bachne ke liye
        if len(game.get_available_moves()) == 9:
            print(f"Agent {self.letter} chooses center (Optimal opening).")
            return 4 
        print(f"\n--- Agent {self.letter} is calculating its move ---")
        best_val, best_move = self.minimax(game, depth=0, alpha=-math.inf, beta=math.inf, is_maximizing=self.is_max)
        print(f"Calculated Best Move: {best_move} with Utility: {best_val}")
        return best_move
    def minimax(self, game, depth, alpha, beta, is_maximizing):
        indent = "  " * depth 
        # base checking
        if game.winner == 'X':
            return 10 - depth, None
        elif game.winner == 'O':
            return -10 + depth, None
        elif not game.has_empty_squares():
            return 0, None
        if is_maximizing:
            max_eval = -math.inf
            best_move = None
            for move in game.get_available_moves():
                game.board[move] = 'X'
                eval_score, _ = self.minimax(game, depth + 1, alpha, beta, False)
                game.board[move] = ' ' #khali space
                print(f"{indent}MAX evaluated move {move} -> Utility: {eval_score}. Alpha: {alpha}, Beta: {beta}")
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = move 
                alpha = max(alpha, eval_score)
                # Alpha-Beta Pruning
                if beta <= alpha:
                    print(f"{indent}[!] ALPHA-BETA CUTOFF triggered at depth {depth}. (Pruning remaining branches)")
                    break
            return max_eval, best_move
        else:
            min_eval = math.inf
            best_move = None
            for move in game.get_available_moves():
                game.board[move] = 'O'
                eval_score, _ = self.minimax(game, depth + 1, alpha, beta, True)
                game.board[move] = ' ' #khaali space dalnay ke liye
                game.winner = None
                print(f"{indent}MIN evaluated move {move} -> Utility: {eval_score}. Alpha: {alpha}, Beta: {beta}")
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = move
                beta = min(beta, eval_score)
                # Alpha-Beta Pruning
                if beta <= alpha:
                    print(f"{indent}[!] ALPHA-BETA CUTOFF triggered at depth {depth}. (Pruning remaining branches)")
                    break
            return min_eval, best_move
def simulate_game():
    game = TicTacToe()
    max_agent = MinimaxAgent('X', is_max=True)
    min_agent = MinimaxAgent('O', is_max=False)
    print("Initial Board:")
    game.print_board()
    current_turn = max_agent
    while game.has_empty_squares():
        move = current_turn.get_best_move(game)
        game.make_move(move, current_turn.letter)
        print(f"\nAgent {current_turn.letter} plays move {move}:")
        game.print_board()
        if game.winner:
            print(f"*** Agent {current_turn.letter} WINS! ***")
            return
        # switching turn 
        current_turn = min_agent if current_turn == max_agent else max_agent
    print("*** Game ended in a DRAW! both optimal ***")
if __name__ == '__main__':
    simulate_game()