from aocd import submit, data

# colors: r, o, y, g, b, v
threeExample = "rgbrgbrgbr" # rgb
twoExample = "?rv" # vr
fiveExample = "o??v???y" #ovyvo
fourExample = "??bg?v??" # bvbg
#data = fiveExample

def removeNewLines(text):
    return "".join(text.splitlines())

def matchPatternOrNoneOnConflict(currentPattern, textToCheckAgainst):
    for idx, char in enumerate(textToCheckAgainst):
        matchingLetter = currentPattern[idx]
        if matchingLetter != char:
            if matchingLetter == "?":
                currentPattern = currentPattern[:idx] + char + currentPattern[idx+1:]
            elif char != "?":
                return None
    return currentPattern

# find smallest repeating pattern, first look at strings of length 1
# if we find a new pattern we abort and go up to next size

def getPatternLength(barcode):
    for lengthOfPattern in range(1, len(barcode)):
        foundPattern = True
        currentPattern = ""
        for i in range(len(barcode))[::lengthOfPattern]:
            pattern = barcode[i:i+lengthOfPattern]
            if currentPattern == "":
                currentPattern = pattern
            else:
                currentPattern = matchPatternOrNoneOnConflict(currentPattern, pattern)
                if currentPattern is None:
                    foundPattern = False
                    break
        if foundPattern:
            return lengthOfPattern

patternLength = getPatternLength(removeNewLines(data))
print(patternLength)
submit(patternLength)