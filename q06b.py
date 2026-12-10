from aocd import submit, data


example = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''

example2 = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
10-11,2
11-5,12
12-7
'''
#data = example
centerNodes, cornerNodes, sideNodes = set(), set(), set()
seenNodes = set()
ring = set()
grid = {}
# first coordinate is height (u), next is width (x)
coordinatesOne = (47,30) # (11,20) # 
coordinatesTwo = (29,59) # (10, 22)# 
coordinatesThree = (56,35) # (12,20) #  

def deconstructConnections():
    for line in data.splitlines():
        originAndConnected = line.split("-")

        for targetNode in originAndConnected[1].split(","):
            grid.setdefault(targetNode, []).append(originAndConnected[0])
            grid.setdefault(originAndConnected[0], []).append(targetNode)

            if len(grid[targetNode]) == 4:
                centerNodes.add(targetNode)

            if len(grid[originAndConnected[0]]) == 4:
                centerNodes.add(originAndConnected[0])
    
    for origin in grid:
        if len(grid[origin]) == 2:
            cornerNodes.add(origin)
            sideNodes.add(origin)
            ring.add(origin)
        elif len(grid[origin]) == 3:
            sideNodes.add(origin)
            ring.add(origin)

def constructCircle():
    currentNode = list(cornerNodes)[0] # start with a cornernode
    ring.remove(currentNode)

    circle = [currentNode]

    while len(ring) > 0:
        neighbors = grid[currentNode]
        for n in neighbors:
            if n in ring:
                currentNode = n
                ring.remove(n)
                circle.append(n)
                break

    return circle

def getGridDimensions(circle):
    # get length from first corner to next, (width), then next corner to the other is height

    width, height = 0, 0
    numberOfCorners = 0
    currentLength = 0

    for node in circle:
        if node in cornerNodes:
            numberOfCorners += 1
        if numberOfCorners == 2:
            width = currentLength
        elif numberOfCorners == 3:
            height = currentLength - width + 1

        currentLength += 1
    return width,height

def hasNotBeenBeenSeen(n):
    return n not in seenNodes

def getFirstRow(startNode, circle):
    row = []
    hasSeenStart = False
    for node in circle:
        if node == startNode:
            hasSeenStart = True
        if hasSeenStart == True:
            row.append(node)
            seenNodes.add(node)
        if node != startNode and node in cornerNodes:
            hasSeenStart = False

    if hasSeenStart != False:
        row.append(circle[0])
        seenNodes.add(circle[0])
    return row

def getNextRow(previousRow):
    row = []
    for node in previousRow:
        nextRowItem = list(filter(hasNotBeenBeenSeen, grid[node]))
        if len(nextRowItem) == 0:
            return None
        row.append(nextRowItem[0])
        seenNodes.add(nextRowItem[0])

    return row


def getPositionFromId(nonTangledGrid, index):
    rowIndex = 0

    for row in nonTangledGrid:
        columnIndex = 0
        for node in row:
            if node == index:
                return (rowIndex, columnIndex)
            columnIndex += 1
        rowIndex += 1

    return (None, None)

def calcDiffTuple(tuple1, tuple2):
    return (tuple1[0] - tuple2[0], tuple1[1] - tuple2[1])

def getNoneTangledGrid():
    deconstructConnections()
    circle = constructCircle()

    
    for cornerNode in cornerNodes:
        seenNodes.clear()
        nonTangeledGrid = []
        row = getFirstRow(cornerNode,circle)
        nextRow = getNextRow(row)
        nonTangeledGrid.append(row)

        while nextRow is not None:
            nonTangeledGrid.append(nextRow)
            nextRow = getNextRow(nextRow)

        #print(nonTangeledGrid)
        
        onePosition = getPositionFromId(nonTangeledGrid, "1")
        twoPosition = getPositionFromId(nonTangeledGrid, "2")
        threePosition = getPositionFromId(nonTangeledGrid, "3")

        print(onePosition, twoPosition, threePosition)

        if calcDiffTuple(coordinatesOne, coordinatesTwo) == calcDiffTuple(onePosition, twoPosition) and calcDiffTuple(coordinatesOne, coordinatesThree) == calcDiffTuple(onePosition, threePosition) and calcDiffTuple(coordinatesTwo, coordinatesThree) == calcDiffTuple(twoPosition, threePosition):
            return nonTangeledGrid
        
    return None


nonTangledGrid = getNoneTangledGrid()
posOfOne = getPositionFromId(nonTangledGrid, "1")
diffY = coordinatesOne[0] - posOfOne[0]
diffX = coordinatesOne[1] - posOfOne[1]
posOfSeven = getPositionFromId(nonTangledGrid, "2026")
posOfSeven = (posOfSeven[0] + diffY, posOfSeven[1] + diffX)

print(posOfSeven)
exit()
