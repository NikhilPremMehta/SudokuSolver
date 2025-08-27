from copy import deepcopy

def sudoku(p):
    global grid
    grid = []
    if not check_valid(p):
        raise Exception("not 9x9, cell with values not in the range 1~9")
    backTrack(p)
    if len(grid) == 1:
        return grid[0]
    else:
        raise Exception("multiple solutions for the same puzzle or the puzzle is unsolvable")


def backTrack(p):
    global grid
    for row in range(9):
        for col in range(9):
            if p[row][col] == 0:
                for num in range(1,10):
                    if possible(p, [row, col], num):
                        p[row][col] = num
                        backTrack(p)
                        p[row][col] = 0
                return
    grid.append(deepcopy(p))

def possible(puzzle,coord,insert_num):
    for number in puzzle[coord[0]]: #Check if in row
        if number == insert_num:
            return False
    for i in range(9): #Check if in column
        if puzzle[i][coord[1]] == insert_num:
            return False

    for i in range(3):
        for j in range(3):
            if puzzle[3*(coord[0]//3)+i][3*(coord[1]//3) + j] == insert_num:
                return False

    return True

def check_valid(puzzle):
    if len(puzzle) != 9 or len(puzzle[0]) != 9:
        return False
    for i in puzzle:
        for j in i:
            if j > 9 or j < 0:
                return False
    return True