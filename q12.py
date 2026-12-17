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

17,17 - 3, 3
25, 25

78, 43 - 15, 8 - 3, 1
3, 1   - 0, 3  - 3, 3 
125, 125

def getPassableNeighbors(mundane, recursive, currentPos, origRoom, sideLength, maxSide, seenNodes, depth = 1):
    row, col = currentPos

    top = (row -1, col)
    left = (row, col - 1)
    right = (row, col + 1)
    bottom = (row + 1, col)

    # also check outside right, bottom
    topItem = getItemFromPos(mundane, recursive, top, origRoom, sideLength, depth) if top not in seenNodes and  top[0] >= 0 and top[1] >= 0 and top[0] < maxSide and top[1] < maxSide else ""
    leftItem = getItemFromPos(mundane, recursive, left, origRoom, sideLength, depth)  if left not in seenNodes and left[0] >= 0 and left[1] >= 0 and left[0] < maxSide and left[1] < maxSide else ""
    rightItem = getItemFromPos(mundane, recursive, right, origRoom, sideLength, depth) if right not in seenNodes and right[0] >= 0 and right[1] >= 0 and right[0] < maxSide and right[1] < maxSide else ""
    bottomItem = getItemFromPos(mundane, recursive, bottom, origRoom, sideLength, depth) if bottom not in seenNodes and bottom[0] >= 0 and bottom[1] >= 0 and bottom[0] < maxSide and bottom[1] < maxSide else ""

    result = []

    if topItem == ".":
        result.append(top)
    if leftItem == ".":
        result.append(left)
    if rightItem == ".":
        result.append(right)
    if bottomItem == ".":
        result.append(bottom)

    return result

def getItemFromPos(mundane, recursive, currentPos, currentRoom, sideLength, depth = 1):
    listOfPos = []

    for i in range(depth + 2): # extra for mundane
        listOfPos.append(currentPos)
        row, col = currentPos
        row /= sideLength
        col /= sideLength
        currentPos = (int(row), int(col))

    for i in range(len(listOfPos) - 1, -1, -1):
        row, col = listOfPos[i]
        row = row % sideLength
        col = col % sideLength

        if i == 0: # last position is for mundane
            return mundane[currentRoom][(row, col)]

        currentRoom = recursive[currentRoom][row, col]


def expandInRecursive(mundane, recursive, currentRoom, depth = 1):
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

def getAllStartPos(mundane, recursive, sideLengthBigMap, sideLengthSmallMap, recursiveDepth):
    print("getting all start pos")
    result = []

    for row in range(sideLengthBigMap):
        room = getItemFromPos(mundane, recursive, (row,0), "T", sideLengthSmallMap, recursiveDepth)
        if room == ".":
            result.append((row, 0))

    return result
        
import heapq, time

def findPathToSafety(mundane, recursive, sideLengthBigMap, sideLengthSmallMap, recursiveDepth, allPos):
    print("finding safety")
    W = sideLengthBigMap
    goal_col = W - 1
    seen = set()
    heap = []
    for p in allPos:
        heapq.heappush(heap, (goal_col - p[1], 0, 0, p))

    best_col, pops, t0, last_print = -1, 0, time.time(), 0

    while heap:
        f, _, g, pos = heapq.heappop(heap)
        if pos in seen:
            continue
        seen.add(pos)
        pops += 1
        if pops % 5_000_000 == 0:
            print(f"  ...visited={pops:,}  f={f:,}  g={g:,}  col={pos[1]:,}  heap={len(heap):,}  "
                f"{(time.time()-t0)/60:.1f} min", flush=True)

        if pos[1] > best_col:
            best_col = pos[1]
            if best_col - last_print >= 10_000:   # print every 10k columns of progress
                last_print = best_col
                el = time.time() - t0
                pct = best_col / goal_col * 100
                eta = el / max(pct, 1e-9) * (100 - pct)
                print(f"best col {best_col:,}/{goal_col:,} ({pct:.2f}%)  steps={g:,}  "
                      f"row={pos[0]:,}  visited={pops:,}  {el/60:.1f} min  ETA~{eta/60:.0f} min", flush=True)

        if pos[1] == goal_col:
            return g
        for n in getPassableNeighbors(mundane, recursive, pos, "T", sideLengthSmallMap, W, seen, recursiveDepth):
            ng = g + 1
            heapq.heappush(heap, (ng + goal_col - n[1], -ng, ng, n))

def printNewWay(mundane, recursive, sideLengthSmallMap, sideLengthBigMap, recursiveDepth, startRoom = "T"):
    for row in range(sideLengthBigMap):
        rowStr = ""
        for col in range(sideLengthBigMap):
            pos = (row, col)
            rowStr += getItemFromPos(mundane, recursive, pos, startRoom, sideLengthSmallMap, recursiveDepth)
        print(rowStr)


mundane, recursive = getRooms(data)
recursiveDepth = 8

sideLengthSmallMap = int(math.sqrt(len(recursive["T"])))
sideLengthBigMap = int(math.pow(int(math.sqrt(len(recursive["T"]))), recursiveDepth + 2))

#printNewWay(mundane, recursive, sideLengthSmallMap, sideLengthBigMap, recursiveDepth, "T")


test1 = (12, 4)
test2 = (18, 2)

#item1 = getItemFromPos(mundane, recursive, test1, "T", sideLengthSmallMap, recursiveDepth)
#print("item1", item1, "test1pos", test1, getPassableNeighbors(mundane, recursive, test1, "T", sideLengthSmallMap, sideLengthBigMap, recursiveDepth))

startPos = getAllStartPos(mundane, recursive, sideLengthBigMap, sideLengthSmallMap, recursiveDepth)
lengthOfPath = findPathToSafety(mundane, recursive, sideLengthBigMap, sideLengthSmallMap, recursiveDepth, startPos)
print(startPos, lengthOfPath)
exit()


expanded = expandInRecursive(mundane, recursive, recursive[startRoom], recursiveDepth) # expandInMundane(mundane, recursive, recursive[startRoom])
printMap(expanded)
##finalMap = expandInMundane(mundane, recursive, expanded)


#printMap(finalMap)