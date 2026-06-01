import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.current_player = "X"
        
        # Create a 3x3 grid for the game logic
        self.board = [["" for _ in range(3)] for _ in range(3)]
        
        # Create a 3x3 grid to hold the actual UI buttons
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        
        self.create_board()

    def create_board(self):
        """Builds the 3x3 grid of buttons on the screen."""
        for row in range(3):
            for col in range(3):
                # Create a button for each cell
                button = tk.Button(self.root, text="", font=('Arial', 40), width=5, height=2,
                                   command=lambda r=row, c=col: self.on_click(r, c))
                button.grid(row=row, column=col)
                self.buttons[row][col] = button

    def on_click(self, row, col):
        """Handles what happens when a user clicks a button."""
        # If the button is empty and no one has won yet
        if self.buttons[row][col]['text'] == "" and self.check_winner() is False:
            
            # Update the button text and the logic board
            self.buttons[row][col]['text'] = self.current_player
            self.board[row][col] = self.current_player

            # Check for a win or a draw
            if self.check_winner():
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
                self.reset_game()
            elif self.check_draw():
                messagebox.showinfo("Game Over", "It's a Draw!")
                self.reset_game()
            else:
                # Switch player
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        """Checks rows, columns, and diagonals for a winning match."""
        # Check rows and columns
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "": return True
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "": return True
            
        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "": return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "": return True
        
        return False

    def check_draw(self):
        """Checks if the board is full with no winner."""
        for row in self.board:
            if "" in row:
                return False
        return True

    def reset_game(self):
        """Clears the board for a new game."""
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for row in range(3):
            for col in range(3):
                self.buttons[row][col]['text'] = ""

# --- This is the code that actually opens the window ---
if __name__ == "__main__":
    root = tk.Tk()           # Creates the main window
    game = TicTacToe(root)   # Initializes our game inside the window
    root.mainloop()          # Tells Python to keep the window open and listen for clicks