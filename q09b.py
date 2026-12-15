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

example3 = '''F-7#F7
L7|FJ|
FJLJFJ
L..7L7
F..L7|
L-J#LJ'''

def isTopBlocked(grid, row, col, isCleaning = ""):
    return row == 0 or grid[row - 1, col] in ["#", "-", "L", "J", isCleaning]  # can be going horizontal
def isTopConnected(grid, row, col, isCleaning = ""):
    return row > 0 and grid[row-1, col] in ["7", "F", "|", isCleaning] # can be going horizontal

def isLeftBlocked(grid, row, col, isCleaning = ""):
    return col == 0 or grid[row, col - 1] in ["#", "|", "7", "J", isCleaning] # can be going horizontal
def isLeftConnected(grid, row, col, isCleaning = ""):
    return col > 0 and grid[row, col - 1] in ["-", "F", "L", isCleaning]

def isBottomBlocked(grid, row, col, height, isCleaning = ""):
    return row == height or grid[row + 1, col] in ["#", "-", "F", "7", isCleaning] # can be going horizontal
def isBottomConnected(grid, row, col, height, isCleaning = ""):
    return row < height and grid[row + 1, col] in ["|", "L", "J", isCleaning] # can be going horizontal

def isRightBlocked(grid, row, col, width, isCleaning = ""):
    return col == width or grid[row, col + 1] in ["#", "|", "F", "L", isCleaning] # can be going horizontal
def isRightConnected(grid, row, col, width, isCleaning = ""):
    return col < width and grid[row, col + 1] in ["-", "J", "7", isCleaning] # can be going horizontal

def hasHorizontalLeftAndRight(grid, row, col, width, isCleaning = ""):
    return col > 0 and col < width and grid[row, col -1] in ["F", "-", "L", isCleaning] and grid[row, col + 1] in ["7", "-", "J", isCleaning]
def hasVerticalTopAndBottom(grid, row, col, height, isCleaning = ""):
    return row > 0 and row < height and grid[row-1, col] in ["F", "|", "7", isCleaning] and grid[row+1, col] in ["L", "|", "J", isCleaning]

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

def getPossibleWires(grid, row, col, height, width):
    
    topPossible = isTopConnected(grid, row, col, ".")
    leftPossible = isLeftConnected(grid, row, col, ".")
    bottomPossible = isBottomConnected(grid, row, col, height, ".")
    rightPossible = isRightConnected(grid, row, col, width, ".")

    top = isTopConnected(grid, row, col)
    left = isLeftConnected(grid, row, col)
    bottom = isBottomConnected(grid, row, col, height)
    right = isRightConnected(grid, row, col, width)

    result = []

    if (bottomPossible and rightPossible) and not (top or left):
        result.append("F")
    if (bottomPossible and leftPossible) and not (top or right):
        result.append("7")
    if (topPossible and rightPossible) and not (bottom or left):
        result.append("L")
    if (topPossible and leftPossible) and not (bottom or right):
        result.append("J")
    if (leftPossible and rightPossible) and not (top or bottom):
        result.append("-")
    if (topPossible and bottomPossible) and not (left or right):
        result.append("|")
    return result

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
    height, width = next(reversed(grid))
    while True:
        foundNew = False

        for (row, col), value in grid.items():
            if value == ".":
                wire = getPossibleWire(grid, row, col, height, width)
                if wire is not None:
                    grid[row, col] = wire
                    foundNew = True

        if not foundNew:
            break

def printGrid(grid):
    height, width = next(reversed(grid))
    for i in range(height + 1):
        row = ""
        for j in range(width + 1):
            row += grid[i,j] 
        print(row)

def navigate(grid, position, fromDirection):
    if position not in grid: return None, None

    row, col = position
    if fromDirection == "top":
        if grid[position] == "|":
            return (row + 1, col), "top"
        elif grid[position] == "J":
            return (row, col - 1), "right"
        elif grid[position] == "L":
            return (row, col + 1), "left"
    elif fromDirection == "bottom":
        if grid[position] == "|":
            return (row - 1, col), "bottom"
        elif grid[position] == "F":
            return (row, col + 1), "left"
        elif grid[position] == "7":
            return (row, col - 1), "right"
    elif fromDirection == "left":
        if grid[position] == "-":
            return (row, col + 1), "left"
        elif grid[position] == "J":
            return (row - 1, col), "bottom"
        elif grid[position] == "7":
            return (row + 1, col), "top"
    elif fromDirection == "right":
        if grid[position] == "F":
            return (row + 1, col), "top"
        elif grid[position] == "L":
            return (row - 1, col), "bottom"
        elif grid[position] == "-":
            return (row, col - 1), "right"
    elif fromDirection == "start":
        if grid[position] in ["F","7", "|"]:
            return (row + 1, col), "top" 
        elif grid[position] in ["-", "L"]:
            return (row, col + 1), "left" 
        elif grid[position] in ["J"]:
            return (row - 1, col), "bottom" 
    
    return None, None

def getFirstReal(grid):
    for pos in grid:
        if grid[pos] != "#":
            return pos

def isClosedLoop(grid, newPos):
    seenPos = set()
    seenPos.add(newPos)
    nextPos, nextDir = navigate(grid, newPos, "start")
   # print("start", newPos, grid[newPos])
   # print(nextDir, nextPos)

    if nextPos == None:
       # print("nextis none", nextPos, newPos)
       # printGrid(grid)
        return False, seenPos
    
    while nextPos not in seenPos:
        seenPos.add(nextPos)
        nextPos, nextDir = navigate(grid, nextPos, nextDir)
      #  print(nextDir, nextPos, grid[nextPos] if nextPos is not None else "None")
        if nextPos is None:
            return False, seenPos

   # print("final", nextPos, nextDir)

    return True, seenPos

def getNumberOfNodesToFix(grid):
    count = 0
    for key in grid:
        if grid[key] != "#":
            count += 1
    return count

def repairGrid(grid, count):
    height, width = next(reversed(grid))

    key = None
    wires = None

    for k, v in grid.items():
        if v == ".":
            possible = getPossibleWires(grid, *k, height, width)

            if not possible:
                return None

            if wires is None or len(possible) < len(wires):
                key = k
                wires = possible

            if len(wires) == 1:
                break

    if key is None:
        isClosed, posSeen = isClosedLoop(grid, getFirstReal(grid))
        return grid if isClosed and len(posSeen) == count else None

    row, col = key

    for wire in wires:
        
        testGrid = grid.copy()
        testGrid[key] = wire
        parseGrid(testGrid)

        isClosed, posSeen = isClosedLoop(testGrid, getFirstReal(testGrid))
        if isClosed and len(posSeen) == count:
            return testGrid
        if isClosed:
            continue

        result = repairGrid(testGrid, count)
        if result is not None:
            return result

    return None


grid = convertToGrid(data)
parseGrid(grid)
printGrid(grid)
count = getNumberOfNodesToFix(grid)
repaired = repairGrid(grid, count)
printGrid(repaired)

totalTimeToPrint = calcPrintTime(repaired)
print("time to print", totalTimeToPrint)
#submit(totalTimeToPrint)