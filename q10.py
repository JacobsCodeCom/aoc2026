from aocd import submit, data


example = '''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################'''

#data = example

def getNeighbors(grid, currentSeen, pos):
  #  print("position neighbors:",pos)
    row, col = pos
    result = []

    if (row - 1, col) in grid and (row - 1, col) not in currentSeen:
        result.append((row -1, col))
    if (row + 1, col) in grid  and (row + 1, col) not in currentSeen:
        result.append((row +1, col))
    if (row, col - 1) in grid  and (row, col - 1) not in currentSeen:
        result.append((row, col - 1))
    if (row, col + 1) in grid  and (row, col + 1) not in currentSeen:
        result.append((row, col + 1))

    return result

def findPathToSafety(grid, robotPos):
    result = [[robotPos]]
    seenNodes = set()

    while True:
       # print(seenNodes)
        lastNodes = result[-1]

        newLastNodes = []
        for l in lastNodes:
            neighbors = getNeighbors(grid, seenNodes, l)
            for n in neighbors:
                if "S" in grid[n]:
                    return len(result)
            newLastNodes.extend(neighbors)
            seenNodes.update(neighbors)
        result.append(newLastNodes)

def buildGrid(data):
    regions = []

    splittedRegions = data.split("\n\n")

    for region in splittedRegions:
        result = {}
        robots = {}
        row = 0
        for line in region.splitlines():
            col = 0
            for c in line:
                col += 1

                if c == "@":
                    robots[(row, col)] = c
                elif c in [".", "S"]:
                    result[(row,col)] = c

            row += 1
        regions.append((result, robots))
        
    return regions


regions = buildGrid(data)
answer = 1

for grid,robots in regions:
    sumDist = 0
    for robot in robots:
        sumDist += findPathToSafety(grid, robot)
    answer *= sumDist
    print(sumDist)

print(answer)
submit(answer)
#print(grid)