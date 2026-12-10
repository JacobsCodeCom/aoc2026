from aocd import submit, data

example = '''Seed: abcde
Password start: 60
Password length: 8'''
#data = example

def getParams(data):
    splitted = data.splitlines()
    seed = splitted[0].split(": ")[1]
    start = int(splitted[1].split(": ")[1])
    length = int(splitted[2].split(": ")[1])

    return seed, start, length

def extendSeed(seed, length, N = 1):
    if len(seed) >= length:
        return seed

    piece = seed[N-1: N-1 + N][::-1]
    seed += piece
    N += 1
    return extendSeed(seed, length, N)

def getPieceOfSeed(seed, start, length):
    return seed[start-1:start+length-1]


seed, start, length = getParams(data)
result = extendSeed(seed, length + start, 1)
password = getPieceOfSeed(result, start, length)
submit(password)