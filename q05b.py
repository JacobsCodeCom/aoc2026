from aocd import submit, data
from math import floor

def normalA(currentNumber, A):
    if currentNumber == 0:
        return A
    return int(str(currentNumber) + str(A))

def AStar(currentNumber, A):
    return currentNumber * A

def ADiv(currentNumber, A):
    return floor(currentNumber/A)

def AtoB(currentNumber, A, B):
    newString = str(currentNumber).replace(A, B)
    return int(newString)

def oct(currentNumber):
    result = ""

    if currentNumber < 8:
        return currentNumber
    while currentNumber != 0:
        remainder = currentNumber % 8
        currentNumber = int(currentNumber / 8)
        result = str(remainder) + result

    return int(result)

def bksp(currentNumber):
    if currentNumber < 10:
        return 0
    return int(str(currentNumber)[:-1])

def detectButtonAndReturnNumber(currentNumber, button):
    button = button.replace("[", "").replace("]", "")

    if "bksp" in button:
        return bksp(currentNumber)
    elif "oct" in button:
        return oct(currentNumber)
    elif "->" in button:
        numbers = button.split("->")
        return AtoB(currentNumber, numbers[0], numbers[1])
    elif "/" in button:
        divNumber = int(button.replace("/", ""))
        return ADiv(currentNumber, divNumber)
    elif "*" in button:
        multNumber = int(button.replace("*", ""))
        return AStar(currentNumber, multNumber)
    else:
        return normalA(currentNumber, int(button))
    
def getAllUniqueButtonCombinations(allButtons, lengthOfCombinations):
    result = []
    for button in allButtons:
        for button2 in allButtons:
            for button3 in allButtons:
                result.append([button, button2, button3])
    return result

def getNumberForCombination(combination):
    currentNumber = 0
    for button in combination:
        currentNumber = detectButtonAndReturnNumber(currentNumber, button)
    return currentNumber

candidates = [["[9]"]]
allPossibleNumbers = {}
example = "[9] [*9] [/2] [1->9] [oct] [bksp]"
# data = example
allButtons = data.split()

while len(candidates) > 0:
    currentCombo = candidates.pop()
    numberFromCombination = getNumberForCombination(currentCombo)
    if numberFromCombination < 10000 and numberFromCombination not in allPossibleNumbers:
        allPossibleNumbers[numberFromCombination] = currentCombo

        for button in allButtons:
            newCombo = currentCombo + [button]
            candidates.append(newCombo)


for combination in getAllUniqueButtonCombinations(allButtons, 3):
    numberFromCombination = getNumberForCombination(combination)
    allPossibleNumbers[numberFromCombination] = combination

submit(sum(allPossibleNumbers.keys()))