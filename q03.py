from aocd import submit, data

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

topLeftHashesY = {}
pairs = []
allHashes = set()

for y in range(len(data.splitlines())):
    prevX = []
    for x in range(len(data.splitlines()[y])):
        if data.splitlines()[y][x] != "#":
            continue

        for prev in prevX:
            pairs.append(((prev, y), (x, y)))

        prevX.append(x)
        allHashes.add((x,y))

sumSquares = 0
for pair in pairs:
    distanceX = pair[1][0] - pair[0][0]

    bottomLeft = (pair[0][0], pair[0][1] + distanceX)
    bottomRight = (pair[1][0],pair[1][1] + distanceX)   

    if bottomLeft in allHashes and bottomRight in allHashes:
        sumSquares += 1

print(sumSquares)