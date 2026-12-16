from aocd import submit, data

example = '''Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##'''

data = example
startRoom = "T"

def getGrid(map):
    grid = {}

    for row, line in enumerate(map.splitlines()):
        for col, c in enumerate(line):
            grid[(row, col)] = c
    
    return grid

def getRooms(data):
    mundane = {}
    recursive = {}
    splittedData = data.split("\n\n")
    currentRoom = None

    for idx, splitted in enumerate(splittedData):
        if idx % 3 == 0:
            roomNumber = splitted.split("\"")[-2]
            currentRoom = roomNumber
        elif (idx - 1) % 3 == 0:
            recursive[currentRoom] = getGrid(splitted)
        elif (idx - 2) % 3 == 0:
            mundane[currentRoom] = getGrid(splitted)

    return mundane, recursive

def expandPosition():
    pass

def printMap(map):
    lastRow, lastCol = list(map)[-1]
    for row in range(lastRow + 1):
        rowToPrint = ""
        for col in range(lastCol + 1):
            rowToPrint += map[(row,col)]
        print(rowToPrint)


import math
def expandInMundane(mundane, recursive, recursiveToExpand):
    result = {}

    for basePos, otherRoom in recursiveToExpand.items():
        baseRow, baseCol = basePos

        numberOfItems = int(math.sqrt(len(mundane[otherRoom])))
        for otherRoomPosition, value in mundane[otherRoom].items():
            otherRow, otherCol = otherRoomPosition

            newRow = baseRow * numberOfItems + otherRow
            newCol = baseCol * numberOfItems + otherCol

            result[(newRow, newCol)] = value
        #printMap(result)

    return result

# 1, 1
# 6, 6
# 26, 26
# 126, 126
# 6, 10 = t

def getRoomFromPos(mundane, recursive, currentPos, currentRoom, sideLength, depth = 1):
    for i in range(depth + 1):
        baseRow, baseCol = currentPos

        newRow = baseRow % sideLength + (i * sideLength)
        newCol = baseCol % sideLength + (i * sideLength)
        currentPos = (newRow,newCol)
       # currentRoom = recursive[currentRoom][currentPos]
        print(currentPos, currentRoom)



    return currentPos


def expandInRecursive(mundane, recursive, currentRoom, depth = 1):
    print(depth)
    if depth == 0:
        return currentRoom

    newRoom = {}
    for pos, value in currentRoom.items():
        baseRow, baseCol = pos
        otherR = recursive[value]
        numberOfItems = int(math.sqrt(len(otherR)))

        for otherPos, otherValue in otherR.items():
            otherRow, otherCol = otherPos

            newRow = baseRow * numberOfItems + otherRow
            newCol = baseCol * numberOfItems + otherCol

            newRoom[(newRow, newCol)] = otherValue
    
    return expandInRecursive(mundane, recursive, newRoom, depth - 1)

mundane, recursive = getRooms(data)

room = getRoomFromPos(mundane, recursive, (1,3), "T", 5, 1)
expanded = expandInRecursive(mundane, recursive, recursive[startRoom], 1) # expandInMundane(mundane, recursive, recursive[startRoom])

printMap(expanded)
print(room)
##finalMap = expandInMundane(mundane, recursive, expanded)


#printMap(finalMap)