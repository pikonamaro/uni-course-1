def check_pos(board,row,col,num):

    if num in board[row]:
        return False
    
    for i in range(9):
        if num == board[i][col]:
            return False
        
    box_Y = row//3
    box_X = col//3
    
    nums_in_box = []
    for tmp in board[(((box_Y+1)*3)-3):(((box_Y+1)*3))]:
        nums_in_box.append(tmp[(((box_X+1)*3)-3):(((box_X+1)*3))])

    for i in range(3):
        if num in nums_in_box[i]:
            return False
    
    return True

def find_next_free(board):
    for row_cnt , row in enumerate(board):
        for num_cnt, num in enumerate(row):
            if num == 0:
                return row_cnt,num_cnt
    return None


def solve_recursive(board):
    empty = find_next_free(board)
    if not empty:
        return True  # solved!

    row, col = empty
    for num in range(1, 10):
        if check_pos(board, row, col, num):
            board[row][col] = num

            if solve_recursive(board):
                return True

            board[row][col] = 0  # backtrack

    return False