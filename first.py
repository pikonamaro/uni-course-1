from time import sleep
import os


board = None
moves = 0

def boardClear():
    global board
    global moves 
    board = []

    for i in range(3):
        row = [" "] * 3   # Creates a new list each time
        board.append(row)

    moves = 0
    
def printBoard():
    #clear prev screen
    CURSOR_UP_ONE = '\x1b[1A' # Cursor up one line
    ERASE_LINE = '\x1b[2K' # Erase current line

    for _ in range(os.get_terminal_size().lines):
        print(CURSOR_UP_ONE + ERASE_LINE,end='') 
    #print new board
    print("------Tic-Tac-Toe------")
    print("")
    print("")
    print("    A B C")
    for i in range(3):
        print("   ",end="")
        for _ in range(7):
            print("-",end="")
        print("")
        print(" ",end="")
        print(i+1,end="")
        print(" ",end="")
        for j in range(3):
            print("|",end="")
            print(board[i][j],end="")
        print("|")
    print("   ",end="")
    for _ in range(7):
        print("-",end="")
    print("")
    print("")
    
def inputMenu():
    global board
    global moves
    
    #input
    print("Where to place the ",end="")
    print("X"if moves%2 else "O",end='')
    place = input(":")
    #check+sort out
    place = place.lower()
    if len(place) == 2:
        if place[0] in ["a","b","c"] and place[1] in ["1","2","3"]:
            col = ord(place[0])-ord("a")+1
            row = int(place[1])
        
        elif place[1] in ["a","b","c"] and place[0] in ["1","2","3"]:
            col = ord(place[1])-ord("a")+1
            row = int(place[0])
            
        else:
            print("Wrong input coordinates. Try again!")
            sleep(1)
            return
    else:
        print("Wrong input coordinates. Try again!")
        sleep(1)
        return

    #input vaji 
    #gledame dali mojem da go slojim
    if(board[row-1][col-1] == " "):
        board[row-1][col-1]= "X"if moves%2 else "O"
        moves+= 1
        sleep(0.5)
    else:
        print("Space ocupied. Try again!")
        sleep(1)


def winCheck():
    global board
    if moves >= 9:
        print("Out of possible moves - Draw")
        sleep(1)
        return True
    if board[0][0] == board[0][1] == board[0][2] != " ":
        print("WIN FOR " + board[0][0])
        sleep(1)
        return True
    if board[1][0] == board[1][1] == board[1][2] != " ":
        print("WIN FOR " + board[1][0])
        sleep(1)
        return True
    if board[2][0] == board[2][1] == board[2][2] != " ":
        print("WIN FOR " + board[1][0])
        sleep(1)
        return True

    if board[0][0] == board[1][0] == board[2][0] != " ":
        print("WIN FOR " + board[0][0])
        sleep(1)
        return True
    if board[0][1] == board[1][1] == board[2][1] != " ":
        print("WIN FOR " + board[0][1])
        sleep(1)
        return True
    if board[0][2] == board[1][2] == board[2][2] != " ":
        print("WIN FOR " + board[0][2])
        sleep(1)
        return True
    
    if board[0][0] == board[1][1] == board[2][2] != " ":
        print("WIN FOR " + board[0][0])
        sleep(1)
        return True
    if board[0][2] == board[1][1] == board[2][0] != " ":
        print("WIN FOR " + board[0][2])
        sleep(1)
        return True
    
        
    
if __name__=="__main__":
    while 1:  
        boardClear()
        while 1:
            printBoard()
            inputMenu()
            if winCheck():
               break