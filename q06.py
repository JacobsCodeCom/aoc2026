from aocd import submit, data


example = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''
#data = example
centerNodes, cornerNodes, sideNodes = set(), set(), set()
grid = {}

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
        elif len(grid[origin]) == 3:
            sideNodes.add(origin)

def getNextRight(currentNode, previousNode = None):
    neighbors = grid[currentNode]
    closeEdge = None
    for n in neighbors:
        if n != previousNode and n in sideNodes:
            return n, False
        if n in cornerNodes:
            closeEdge = n
    return closeEdge, True

def addToRow(visitedNodes, currentRow, node):
    currentRow.append(node)
    visitedNodes.add(node)

def getRow(visitedNodes, currentRow = [], starterCorner = None):
    if starterCorner == None:
        starterCorner = list(cornerNodes)[0]
    addToRow(visitedNodes, currentRow, starterCorner)

    neighbors = grid[starterCorner]
    nextRight = None
    potentialCorner = None

    for n in neighbors:
        if n not in visitedNodes:
            if n in sideNodes:
                nextRight = n
                break 
            if n in cornerNodes:
                potentialCorner = n
    if nextRight is not None:
        getRow(visitedNodes, currentRow, nextRight)
    else:
        addToRow(visitedNodes, currentRow, potentialCorner)

def addSidesToSeen(seenNodes, currentMiddle):
    print("middle ", currentMiddle)
    neighbors = grid[currentMiddle]
    for n in neighbors:
        count = 0
        for k in grid[n]:
            if k in seenNodes:
                count += 1
        if count == 1:
            seenNodes.add(n)
    seenNodes.add(currentMiddle)

def getCenterNodeAndNext(seenNodes, row):
    center = row[int(len(row) / 2)]
    neighbors = grid[center]

    for n in neighbors:
        if n not in seenNodes:
            return center, n

def getNextNode(seenNodes, currentCenter):
    neighbors = grid[currentCenter]

    for n in neighbors:
        if n not in seenNodes:
            count = 0
            for k in grid[n]:
                if k in seenNodes:
                    count += 1
            if count == 1:
                return n

def getCenter(column):
    return column[int(len(column) / 2)]

def constructGridFromConnections():
    row = []
    visitedNodes = set()
    getRow(visitedNodes,row)
    center, nextNode = getCenterNodeAndNext(visitedNodes, row)
    column = [center]

    while nextNode is not None:
        column.append(nextNode)
        addSidesToSeen(visitedNodes, nextNode)
        nextNode = getNextNode(visitedNodes, nextNode)
    

    print(row, column)
    middleNode = getCenter(column)
    print("center", middleNode)
    submit(middleNode)


    

deconstructConnections()
constructGridFromConnections()
