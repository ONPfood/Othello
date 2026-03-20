import tkinter as tk
from tkinter import messagebox

BOARD_SIZE = 8
CELL_SIZE = 60

class Othello:
    def __init__(self, root):
        self.root = root
        self.root.title("Othello (GUI Version)")
        self.canvas = tk.Canvas(root, width=BOARD_SIZE*CELL_SIZE, height=BOARD_SIZE*CELL_SIZE)
        self.canvas.pack()
        
        # 종료 버튼
        self.quit_btn = tk.Button(root, text="Quit", command=self.quit_game)
        self.quit_btn.pack(pady=5)
        
        self.board = [[' ']*BOARD_SIZE for _ in range(BOARD_SIZE)]
        self.board[3][3] = 'W'
        self.board[3][4] = 'B'
        self.board[4][3] = 'B'
        self.board[4][4] = 'W'
        
        self.current_color = 'B'
        self.draw_board()
        self.canvas.bind("<Button-1>", self.click)
    
    def draw_board(self):
        self.canvas.delete("all")
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="green", outline="black")
                if self.board[r][c] != ' ':
                    color = "black" if self.board[r][c]=='B' else "white"
                    self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, fill=color)
    
    def can_flip(self, row, col, color, dr, dc):
        r, c = row + dr, col + dc
        flipped = []
        while 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
            if self.board[r][c] == ' ':
                return []
            if self.board[r][c] == color:
                return flipped
            flipped.append((r, c))
            r += dr
            c += dc
        return []
    
    def valid_moves(self, color):
        moves = {}
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] != ' ':
                    continue
                flips_total = []
                for dr in [-1,0,1]:
                    for dc in [-1,0,1]:
                        if dr==0 and dc==0:
                            continue
                        flips = self.can_flip(r, c, color, dr, dc)
                        if flips:
                            flips_total.extend(flips)
                if flips_total:
                    moves[(r,c)] = flips_total
        return moves
    
    def make_move(self, row, col, color, flips):
        self.board[row][col] = color
        for r,c in flips:
            self.board[r][c] = color
    
    def click(self, event):
        col = event.x // CELL_SIZE
        row = event.y // CELL_SIZE
        moves = self.valid_moves(self.current_color)
        if (row, col) in moves:
            self.make_move(row, col, self.current_color, moves[(row,col)])
            self.current_color = 'B' if self.current_color=='W' else 'W'
            self.draw_board()
            if not self.valid_moves(self.current_color):
                self.current_color = 'B' if self.current_color=='W' else 'W'
                if not self.valid_moves(self.current_color):
                    self.game_over()
        else:
            print("Invalid move")
    
    def game_over(self):
        b_count = sum(row.count('B') for row in self.board)
        w_count = sum(row.count('W') for row in self.board)
        msg = f"Game Over!\nB: {b_count}, W: {w_count}\n"
        if b_count > w_count:
            msg += "Black wins!"
        elif w_count > b_count:
            msg += "White wins!"
        else:
            msg += "Draw!"
        messagebox.showinfo("Game Over", msg)
        self.root.destroy()
    
    def quit_game(self):
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = Othello(root)
    root.mainloop()