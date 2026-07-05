board = [[0, 0, 0],
         [0, 0, 0],
         [0, 0, 0]]

def horizontal(y, array):
    line = True
    x = 0
    while x <= 2:
        if array[y][x] == 0:
            line = False
        x = x + 1
    return line

def vertical(x, array):
    line = True
    y = 0
    while y <= 2:
        if array[y][x] == 0:
            line = False
        y = y + 1
    return line

def diagonalDown(array):
    x = 0
    y = 0
    line = True
    while y <= 2:
        if array[y][x] == 0:
            line = False
        y = y + 1
        x = x + 1
    return line

def diagonalUp(array):
    x = 0
    y = 2
    line = True
    while y >= 0:
        if array[y][x] == 0:
            line = False
        y = y - 1
        x = x + 1
    return line



def detect(array, x, y):
    lose = False
    for y in range(2):
        if horizontal(y, board) == True:
            lose = True

    for x in range(2):
        if vertical(x, board) == True:
            lose = True
    if diagonalDown(board) == True:
        lose == True
    if diagonalUp(board) == True:
        lose == True