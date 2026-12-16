from aocd import submit, data

roadPattern = "roygbv"

def getDistanceBetweenLetters(letter1, letter2):
    if letter1 == letter2:
        return 6
    else:
        return (roadPattern.index(letter2) + 6 - roadPattern.index(letter1)) % 6

def getDistance():
    sumDistance = 0

    if data[0] != "r":
        sumDistance += getDistanceBetweenLetters("r", data[0])

    for index in range(len(data) - 1):
        letter = data[index]
        nextLetter = data[(index + 1) % len(data)]
        nextStepDistance = getDistanceBetweenLetters(letter, nextLetter)
        sumDistance += nextStepDistance

    return sumDistance

distance = getDistance()
submit(distance, part="a", day=2, year=2026)

