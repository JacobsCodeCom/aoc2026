from aocd import submit, data

example = '''...#..
......
F...F.
L..7..
......
...#..'''

example2 = '''..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........'''


#data = example2

def isTopBlocked(grid, row, col):
    return row is 0 or grid[row - 1, col] in ["#", "-", "L", "J"] # can be going horizontal
def isTopConnected(grid, row, col):
    return row > 0 and grid[row-1, col] in ["7", "F", "|"] # can be going horizontal

def isLeftBlocked(grid, row, col):
    return col is 0 or grid[row, col - 1] in ["#", "|", "7", "J"] # can be going horizontal
def isLeftConnected(grid, row, col):
    return col > 0 and grid[row, col - 1] in ["-", "F", "L"]

def isBottomBlocked(grid, row, col, height):
    return row == height or grid[row + 1, col] in ["#", "-", "F", "7"] # can be going horizontal
def isBottomConnected(grid, row, col, height):
    return row < height and grid[row + 1, col] in ["|", "L", "J"] # can be going horizontal

def isRightBlocked(grid, row, col, width):
    return col == width or grid[row, col + 1] in ["#", "|", "F", "L"] # can be going horizontal
def isRightConnected(grid, row, col, width):
    return col < width and grid[row, col + 1] in ["-", "J", "7"] # can be going horizontal

def hasHorizontalLeftAndRight(grid, row, col, width):
    return col > 0 and col < width and grid[row, col -1] in ["F", "-", "L"] and grid[row, col + 1] in ["7", "-", "J"]
def hasVerticalTopAndBottom(grid, row, col, height):
    return row > 0 and row < height and grid[row-1, col] in ["F", "|", "7"] and grid[row+1, col] in ["L", "|", "J"]

def getPossibleWire(grid, row, col, height, width):
    topBlocked = isTopBlocked(grid, row, col)
    leftBlocked = isLeftBlocked(grid, row, col)
    bottomBlocked = isBottomBlocked(grid, row, col, height)
    rightBlocked = isRightBlocked(grid, row, col, width)

    top = isTopConnected(grid, row, col)
    left = isLeftConnected(grid, row, col)
    bottom = isBottomConnected(grid, row, col, height)
    right = isRightConnected(grid, row, col, width)

    if (topBlocked and leftBlocked) or (bottom and right):
        return "F"
    elif (topBlocked and rightBlocked) or (bottom and left):
        return "7"
    elif (bottomBlocked and leftBlocked) or (top and right):
        return "L"
    elif (bottomBlocked and rightBlocked) or (top and left):
        return "J"
    elif (topBlocked and bottomBlocked) or (left and right):
        return "-"
    elif (leftBlocked and rightBlocked) or (top and bottom):
        return "|"
    return None

def calcPrintTime(grid):
    timeToPrint = {"J": 13, "L":11, "7": 7, "F": 5, "-": 3, "|":2}
    totalTime = 0

    for position in grid:
        if grid[position] in timeToPrint:
            row, col = position
            base = 1 + col * 1000 + row
            totalTime += base * timeToPrint[grid[position]]
    
    return totalTime

def convertToGrid(data):
    grid = {}
    row = 0

    for line in data.splitlines():
        col = 0

        for symbol in line:
            grid[(row,col)] = symbol
            col += 1

        row += 1

    return grid

def parseGrid(grid): # if found something return true
    print("parse grid")
    height, width = list(grid)[-1]
    foundNew = False
    for key in grid:
        if grid[key] == ".":
            row, col = key
            wire = getPossibleWire(grid, row, col, height, width)
            if wire is not None:
                grid[key] = wire
                foundNew = True

    if foundNew is True:
        parseGrid(grid)

def printGrid(grid):
    height, width = list(grid)[-1]
    for i in range(height + 1):
        row = ""
        for j in range(width + 1):
            row += grid[i,j] 
        print(row)


grid = convertToGrid(data)
parseGrid(grid)
printGrid(grid)

totalTimeToPrint = calcPrintTime(grid)
print("time to print", totalTimeToPrint)
submit(totalTimeToPrint)