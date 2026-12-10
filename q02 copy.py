from aocd import submit, data

pathFindingMap = "roygbv"
lettersDistanceToEachtoher = {}

def getDistanceBetweenLetters(letter1, letter2):
    if letter1 == letter2:
        return 6
    else:
        return (pathFindingMap.index(letter2) + 6 - pathFindingMap.index(letter1)) % 6


assert(getDistanceBetweenLetters("r", "y") == 2)
assert(getDistanceBetweenLetters("r", "v") == 5)
assert(getDistanceBetweenLetters("v", "v") == 6)
assert(getDistanceBetweenLetters("b", "r") == 2)