from aocd import submit, data

pathFindingMap = "roygbv"
sortString = "rvbgyo"
test1= "vrvbvg" # 33 rvvvbg - 6,5,6,6,5,5
test2 = "groovyyoyo" # 55 rvgyyyoooo - 6,5,5,5,6,6,1,6,6,6
test3 = "roygbvroygbvroygbv" # 103

# data = test3

def getDistanceBetweenLetters(letter1, letter2):
    if letter1 == letter2:
        return 6
    else:
        return (pathFindingMap.index(letter2) + 6 - pathFindingMap.index(letter1)) % 6

sortedData = sorted(data, key=sortString.index)

maxDistance = 0
currentLetter = "r" # starting at r

for letter in sortedData:
    if currentLetter != letter:
        maxDistance += getDistanceBetweenLetters(currentLetter, letter)
        print("same: " + letter + " - " + str(maxDistance))
        currentLetter = letter
    else:
        maxDistance += 6
        print("different: " + letter + " - " + str(maxDistance))

print(maxDistance)
submit(maxDistance, part="b", day=2, year=2026)