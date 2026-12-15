from aocd import submit, data

example = '''Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##'''

data = example
startRoom = "T"

def getGrid(map):
    grid = {}

    for row, line in enumerate(map.splitlines()):
        for col, c in enumerate(line):
            grid[(row, col)] = c
    
    return grid

def getRooms(data):
    mundane = {}
    recursive = {}
    splittedData = data.split("\n\n")
    currentRoom = None

    for idx, splitted in enumerate(splittedData):
        if idx % 3 == 0:
            roomNumber = splitted.split("\"")[-2]
            currentRoom = roomNumber
        elif (idx - 1) % 3 == 0:
            recursive[currentRoom] = getGrid(splitted)
        elif (idx - 2) % 3 == 0:
            mundane[currentRoom] = getGrid(splitted)

    return mundane, recursive
        
def expandInMundane(mundane, recursive, startRoom):
    result = {}

    for pos, otherRoom in recursive[startRoom].items():
        print(pos, value, startRoom)
        exit()

mundane, recursive = getRooms(data)
expandInMundane(mundane, recursive, "T")

print(mundane)