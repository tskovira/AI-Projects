#!/usr/bin/env python3
"""
Sudoku Solver
----------------------------
This program reads Sudoku puzzles from .sdk files and provides basic 
functionality to display and manipulate them.

.sdk file format:
- 9 lines of 9 characters each
- Each character is either a digit 1-9 or '.' representing an empty cell
- Example:
  .....67..
  1....5...
  .98......
  etc.
"""
import time
backtrack_count = 0  # Global counter


class SudokuBoard:
    """Represents a 9x9 Sudoku board."""
    
    def __init__(self, filename=None):
        """Initialize a new Sudoku board, optionally loading from a file."""
        # Initialize an empty 9x9 board (0 represents empty cells)
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        
        if filename:
            self.load_from_file(filename)
    
    def load_from_file(self, filename):
        """Load a Sudoku puzzle from a .sdk file."""
        try:
            with open(filename, 'r') as file:
                for i, line in enumerate(file):
                    if i >= 9:  # Ensure we only read 9 lines
                        break
                    
                    line = line.strip()
                    for j, char in enumerate(line[:9]):  # Limit to first 9 characters
                        if char == '.':
                            self.board[i][j] = 0  # Empty cell
                        elif char.isdigit() and '1' <= char <= '9':
                            self.board[i][j] = int(char)
                        else:
                            # Invalid character, default to empty
                            self.board[i][j] = 0
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
        except Exception as e:
            print(f"Error loading file: {e}")
    
    def save_to_file(self, filename):
        """Save the current Sudoku puzzle to a .sdk file."""
        try:
            with open(filename, 'w') as file:
                for row in self.board:
                    line = ''.join(['.' if cell == 0 else str(cell) for cell in row])
                    file.write(line + '\n')
            print(f"Puzzle saved to {filename}")
        except Exception as e:
            print(f"Error saving file: {e}")
    
    def print_board(self):
        """Print the Sudoku board in a readable format."""
        print("┌───────┬───────┬───────┐")
        for i, row in enumerate(self.board):
            print("│", end=" ")
            for j, cell in enumerate(row):
                if cell == 0:
                    print(".", end=" ")
                else:
                    print(cell, end=" ")
                if j % 3 == 2 and j < 8:
                    print("│", end=" ")
            print("│")
            if i % 3 == 2 and i < 8:
                print("├───────┼───────┼───────┤")
        print("└───────┴───────┴───────┘")
    
    def is_valid_move(self, row, col, num):
        """Check if placing number 'num' at position (row, col) is valid."""
        # Check row
        for j in range(9):
            if self.board[row][j] == num:
                return False
        
        # Check column
        for i in range(9):
            if self.board[i][col] == num:
                return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if self.board[i][j] == num:
                    return False
        
        return True
    
    def find_empty_cell(self):
        """Find the first empty cell in the board."""
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None  # No empty cells
    
    def forward_checking(self, row, col):
        """Forward Checking Constraint Propagation Technique."""
        valid_numbers = [] #empty list
        for num in range(1, 10):
            if self.is_valid_move(row, col, num):#if the number is valid add it to the list
                valid_numbers.append(num)
        return valid_numbers # return list of valid numbers

    def solve(self):
        """Function to solve the Sudoku solver."""
        global backtrack_count
        empty = self.find_empty_cell() #searchs for first empty cell
        if not empty: # if all cells are full, the puzzle is solved
            return True

        row, col = empty #get the row and col of an empty cell
        valid_numbers = self.forward_checking(row, col) #uses forward checking for all valid numbers of a cell
        for num in valid_numbers: #try each number 
            self.board[row][col] = num # place the number in the cell
            if self.solve(): #recursively solve the puzzle
                return True # solved
            self.board[row][col] = 0 #backtrack: remove the number that did not work and try the next one
            backtrack_count += 1
        return False # if no valid number worked backtrack all the way back



def main():
    """Main function to demonstrate the Sudoku solver."""
    import sys
    print("Usage: python sudoku_solver.py <filename.sdk>")
    if len(sys.argv) < 2:
        try:
            filename = "sample_puzzle.sdk"
            print(f"Attempting to load in the sample puzzle from {filename}...")
            board = SudokuBoard(filename)
        except FileNotFoundError:
            print("Sample puzzle not found")
            print("Creating an empty board for demonstration...")
            board = SudokuBoard()
    else:
        filename = sys.argv[1]
        print(f"Loading puzzle from {filename}...")
        board = SudokuBoard(filename)
    
    print("\nInitial Sudoku puzzle:")
    board.print_board()
    

    print("\nSolving...")
    start_time = time.time()
    if board.solve():
        end_time = time.time()
        print("\nSolution found:")
        board.print_board()
        print(f"\nRuntime: {end_time - start_time:.2f} seconds")
        print(f"Backtracking steps: {backtrack_count}")
    else:
        print("\nNo solution exists for this puzzle.")


if __name__ == "__main__":
    main()