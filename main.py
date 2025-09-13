import tkinter as tk, tkinter.messagebox as msg

class TicTacToe:
    def __init__(self, root):
        self.root = root; root.title("Tic-Tac-Toe")
        self.player = 'X'; self.board = [None]*9
        self.buttons = []
        self.build()

    def build(self):
        frm = tk.Frame(self.root); frm.pack()
        for i in range(9):
            b = tk.Button(frm, text='', width=6, height=3, command=lambda i=i: self.click(i))
            b.grid(row=i//3, column=i%3)
            self.buttons.append(b)
        tk.Button(self.root, text="Restart", command=self.restart).pack(pady=8)

    def click(self, i):
        if self.board[i]: return
        self.board[i] = self.player; self.buttons[i].config(text=self.player)
        if self.check_win(self.player):
            msg.showinfo("Game Over", f"Player {self.player} wins!"); self.disable()
            return
        if all(self.board):
            msg.showinfo("Game Over", "Draw"); return
        self.player = 'O' if self.player=='X' else 'X'

    def check_win(self, p):
        wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in wins:
            if self.board[a]==p and self.board[b]==p and self.board[c]==p:
                return True
        return False

    def disable(self):
        for b in self.buttons: b.config(state='disabled')

    def restart(self):
        self.player='X'; self.board=[None]*9
        for b in self.buttons: b.config(text='', state='normal')

if __name__ == '__main__':
    root = tk.Tk(); app = TicTacToe(root); root.mainloop()
