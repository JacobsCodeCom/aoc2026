from aocd import submit, data

example = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''

# data = example

def deconstructData(data):
    shovel = None
    positionsKnown = {}
    positionsBetween = {}
    positionsRelative = {}

    for line in data.splitlines():
        if "is at" in line: # known
            tmp = line.split(",")
            tmp2 = tmp[0].split(" ")
            start = tmp2[0]

            print("tmp, tmp2", tmp, tmp2)
            x = int(tmp2[-1])
            y = int(tmp[-1])

            if "SHOVEL" in line:
                shovel = ("known", {start: (x,y)})
            else:
                positionsKnown[start] = (x,y)

        elif "between" in line: # between
            tmp = line.split(" and ")
            tmp2 = tmp[0].split(" ")
            middleLetter = tmp2[0]
            firstLetter = tmp2[-1]

            if "SHOVEL" in line:
                shovel = ("between", {middleLetter: (firstLetter, tmp[-1])})
            else:
                positionsBetween[middleLetter] = (firstLetter, tmp[-1])
        elif "from" in line: # relative
            tmp = line.split(" ")
            firstLetter = tmp[0]
            digits = tmp[2].split(",")

            print("tmp, digits", tmp, digits)
            xDistance = int(digits[0])
            yDistance = int(digits[1])
            if "SHOVEL" in line:
                shovel = ("relative", {firstLetter: [tmp[-1], xDistance, yDistance]})
            else:
                positionsRelative[firstLetter] = [tmp[-1], xDistance, yDistance]

    print("between", positionsBetween)
    print("known", positionsKnown)
    print("shovel", shovel)
    print("positionsRelative", positionsRelative)

    # make positions relative known


    return shovel, positionsRelative, positionsBetween, positionsKnown

def makeChain(chain, current, known, relative, between):
    if current in known:
        print(current, "is known", "chain: ", chain)
        result = (chain + "-" + current)[1:].split("-")
        print(result)
        result.reverse()
        return result
    
    if current in relative:
        print(current, "is in relative with", next(iter(relative[current])), "chain: ", chain)
        return makeChain(chain + "-" + current, next(iter(relative[current])), known, relative, between)
    elif current in between:
        nodes = between[current]
        print(current, "is in between", nodes[0], "and: ", nodes[1] , "chain: ", chain)
        return makeChain(chain + "-" + nodes[0] + "-" + current, nodes[1], known, relative, between)

    print("what")

allChains = []
def solveChain(chain, shovel, relative, between, known):
    allChains.append(chain)
    for fromNode, toNode in zip(chain, chain[1:]):
        print("from", fromNode, "to", toNode)
        if toNode in relative:
            other = next(iter(relative[toNode]))
            known[toNode] = (known[other][0] + relative[toNode][1], known[other][1] + relative[toNode][2])
            print("rel", fromNode, toNode, relative[toNode][1], relative[toNode][2])
        elif toNode in between:
            otherNodes = between[toNode]

            for other in otherNodes:
                if other not in known:
                    newChain = makeChain("", other, known, relative, between)
                    print("new chain", newChain)
                    solveChain(newChain, shovel, relative, between, known)

            print("other", otherNodes, "middle", toNode, "from", fromNode)
            known[toNode] = (int((known[otherNodes[0]][0] + known[otherNodes[1]][0]) / 2), int((known[otherNodes[0]][1] + known[otherNodes[1]][1]) / 2))

            print("tonode", toNode, "other", otherNodes)
            print(fromNode, toNode)

def solve(shovel, relative, between, known):
    print(shovel)
    exit()
    typeOfShovel = shovel[0]
    if typeOfShovel == "relative": # mine is
        print(shovel[1])
        chain = makeChain("", shovel[1]["SHOVEL"][0], known, relative, between)
        print("after rev", chain)
        solveChain(chain, shovel, relative, between, known)
        positionOfRelativeToShovel = known[shovel[1]["SHOVEL"][0]]
        print(shovel)
        print(positionOfRelativeToShovel)
        shovelPosition = positionOfRelativeToShovel[0] + shovel[1]["SHOVEL"][1], positionOfRelativeToShovel[1] + shovel[1]["SHOVEL"][2]
        print(shovelPosition)
        exit()


shovel, relative, between, known = deconstructData(data)
solve(shovel, relative, between, known)