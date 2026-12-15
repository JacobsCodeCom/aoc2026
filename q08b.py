from aocd import submit, data

example = '''Seed: abcde
Password start: 60
Password length: 8'''
data = example

def getParams(data):
    splitted = data.splitlines()
    seed = splitted[0].split(": ")[1]
    start = int(splitted[1].split(": ")[1])  + 100000000000000
    length = int(splitted[2].split(": ")[1])

    return seed, start, length

def extendSeed(seed, length, N = 1):
    while len(seed) < length:
        piece = seed[N-1: N-1 + N][::-1]
        seed += piece
        N += 1

    return seed, N

def getNumberOfRoundsNeeded(i, seedLength):
    N = 1

    roundStart = seedLength
    while roundStart + N <= i:
        roundStart += N
        N += 1
    return N, roundStart

def getCharAtIndex(seed, index):
    while index >= len(seed):              # not in the original seed yet
        N, roundStart = getNumberOfRoundsNeeded(index, len(seed))
        first = 2 * N - 2                  # what the round's first index copied (18)
        steps = index - roundStart         # how far into the round we are (59 - 50 = 9)
        index = first - steps              # where this index was copied from (9)
    return seed[index]

def getPieceOfSeed(seed, start, length):
    return seed[start-1:start+length-1]


seed, start, length = getParams(data)
N, roundStart = getNumberOfRoundsNeeded(59, len(seed))
password = ""
for i in range(start - 1, start - 1 + length):
    password += getCharAtIndex(seed, i)

print(password)
