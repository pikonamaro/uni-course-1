import os
from mainfunc import *

def boardClear(size, board):
    board.clear()
    for _ in range(size):
        row = [" "] * size  
        board.append(row)


def load_from_file(board):
    with open("sudoku","r") as f:#otvarqme fail
        #check integrity
        lines = []
        for tmp in f:
            lines.append(tmp.strip())
        if len(lines) != 9:
            print("error: lines are not 9")
            return 0
        for line_cnt , line in enumerate(lines):
            if len(line) != 9:
                print("error: not enough input numbers; line: "+ str(line_cnt))
                return 0
            for line_place, num in enumerate(line):
                try:
                    board[line_cnt][line_place] = int(num)
                except:
                    print("error: a character is in the input data(or something with the board input values happened)line: "+str(line_cnt)+" place: "+ str(line_place))
                    return 0
        
        return 1


def print_board(board):
    
    print("Current sudoku board:")
    
    for row_cnt , row in enumerate(board):
        for num_cnt, num in enumerate(row):
            if num == 0:
                print(".",end=" ")
            else:
                print(num,end=" ")
            if num_cnt % 3 == 2 and num_cnt != 8:
                print("|",end=" ")
        if row_cnt % 3 == 2 and row_cnt != 8:
            print("")
            print("------+-------+------")
        else:
            print("")






def solver():
    board = []
    boardClear(9,board)
    
    if(load_from_file(board) == 0):
        return 0
    
    print_board(board)
    
    if solve_recursive(board):
        print("Solved Sudoku:")
        print_board(board)
    else:
        print("No solution found.")
    
    
    

if __name__=="__main__":
    solver()
