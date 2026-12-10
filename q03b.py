from aocd import submit, data


def calculateDistanceXY(pairTuple):
    distanceX = pairTuple[1][0] - pairTuple[0][0]
    distanceY = pairTuple[1][1] - pairTuple[0][1]
    return distanceX, distanceY


twoSquare = '''#..#
.##.
.##.
#..#'''

twoSquare2 = '''#...#..
.......
..#...#
.......
#...#..
.......
..#...#'''

fiveSquare = '''#.#.#
.....
#.#.#
.....
#.#.#'''

tiltedOne = '''
.#...
....#
.....
#....
...#.'''

tiledOne2 = '''
....#..
.......
#......
.......
......#
.......
..#....'''

tiltedSex = '''
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..'''

tiledFive = '''
#.###
.##.#
##.##
.#.#.
.##.#'''

tilted196 = '''
#######
#######
#######
#######
#######
#######
#######'''

data = tiledFive
pairs = []
slantedPairs = {}
allHashes = set()

y = 0
for line in data.splitlines():
    prevX = []
    x = 0
    for char in range(line.split()):
        print(char, x,y)
        if char != "#":
            x += 1
            continue

        for prev in prevX:
            pairs.append(((prev, y), (x, y)))

        prevX.append(x)
        allHashes.add((x,y))
        x += 1
    y += 1

#print(allHashes)

# slanted x, y
for hash in allHashes:
    for otherHash in allHashes:

        # if other pair is below and to right
        if otherHash[1] > hash[1] and otherHash[0] > hash[0]:
            dX, dY = calculateDistanceXY((hash, otherHash))
            distanceKey = (dX, dY)

            if distanceKey not in slantedPairs:
                slantedPairs[distanceKey] = set()

            slantedPairs[distanceKey].add((hash, otherHash))

sumSquares = 0
for pair in pairs:
    distanceX = pair[1][0] - pair[0][0]

    bottomLeft = (pair[0][0], pair[0][1] + distanceX)
    bottomRight = (pair[1][0],pair[1][1] + distanceX)   

    if bottomLeft in allHashes and bottomRight in allHashes:
        sumSquares += 1

# check if the trees in each pair are slanted same way as other pair
for distanceKey in slantedPairs:
    for i, pair in enumerate(slantedPairs[distanceKey]):
        for otherPair in list(slantedPairs[distanceKey])[i + 1:]:
            dX = abs(pair[0][0] - otherPair[0][0])
            dY = abs(pair[1][1] - otherPair[1][1])
            
            if (dY, dX) == distanceKey:
                sumSquares += 1
                print('match! ', pair, otherPair)

print(sumSquares)