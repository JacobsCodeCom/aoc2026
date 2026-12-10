from aocd import submit, data

example = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''

data = example

def deconstructData(data):
    shovel = None
    positionsKnown = {}
    positionsBetween = {}
    positionsRelative = {}
    bookRelative = {}
    bookBetween = {}

    for line in data.splitlines():
        if "is at" in line: # known
            tmp = line.split(",")
            tmp2 = tmp[0].split(" ")
            start = tmp2[0]

            print("tmp, tmp2", tmp, tmp2)
            x = int(tmp2[-1])
            y = int(tmp[-1])

            positionsKnown[start] = (x,y)

        elif "between" in line: # between
            tmp = line.split(" and ")
            tmp2 = tmp[0].split(" ")
            middleLetter = tmp2[0]
            firstLetter = tmp2[-1]
            positionsBetween[middleLetter] = (firstLetter, tmp[-1])

            if firstLetter not in bookBetween:
                bookBetween[firstLetter] = set()
            bookBetween[firstLetter].add(middleLetter)

            if tmp[-1] not in bookBetween:
                bookBetween[tmp[-1]] = set()
            bookBetween[tmp[-1]].add(middleLetter)

            if middleLetter not in bookBetween:
                bookBetween[middleLetter] = set()
            bookBetween[middleLetter].add(middleLetter)


        elif "from" in line: # relative
            tmp = line.split(" ")
            firstLetter = tmp[0]
            digits = tmp[2].split(",")

            print("tmp, digits", tmp, digits)
            xDistance = int(digits[0])
            yDistance = int(digits[1])
            positionsRelative[firstLetter] = [tmp[-1], xDistance, yDistance]


            if firstLetter not in bookRelative:
                bookRelative[firstLetter] = set()
            bookRelative[firstLetter].add(firstLetter)

            if tmp[-1] not in bookRelative:
                bookRelative[tmp[-1]] = set()
            bookRelative[tmp[-1]].add(firstLetter)

    return positionsRelative, positionsBetween, positionsKnown

def solve()

relative, between, known, bookRelative, bookBetween = deconstructData(data)
seenNodes = set()
tree = {"SHOVEL": []}
buildTree(relative, between, known, bookRelative, bookBetween, tree, "SHOVEL", seenNodes)
print(tree)