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
        
def expandInMundane(mundane, recursive, currentRoom):
    result = {}

    baseWidth = 0
    baseHeight = 0

    for _, otherRoom in recursive[startRoom].items():
        for otherRoomPosition, value in mundane[otherRoom].items():
            otherRow, otherCol = otherRoomPosition
            result[(baseHeight + otherRow, baseWidth + otherCol)] = value

        lastHeight, lastWidth = list(mundane[otherRoom])[-1]

        baseHeight += lastHeight + 1
        baseWidth += lastWidth + 1 

    return result

def expandInRecursive(mundane, recursive, startRoom, depth = 1):
    result = recursive[startRoom].copy()

    while depth > 0:
        currentResult = 
        for pos, otherRoom in result.copy().items():
            row, col = pos

            for otherRoomPosition, value in recursive[otherRoom].items():
                otherRow, otherCol = otherRoomPosition

                newPos = (row * 5 + otherRow, col * 5 + otherCol)
                result[newPos] = value
        depth -= 1

    return expandInMundane(mundane, recursive, result)


mundane, recursive = getRooms(data)
expanded = expandInRecursive(mundane, recursive, "T", 2)



print(expanded, len(expanded))