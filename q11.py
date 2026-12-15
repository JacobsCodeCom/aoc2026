from aocd import submit, data

example = '''acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359'''

#data = example
key = 2026

def calculate(acc, line):
    splitted = line.split(" ")
    if splitted[2] == "acc":
        return acc + int(splitted[4])
    else:
        return int(splitted[2]) - acc

def decodeAcc(acc, line):
    if "<" in line:
        condition = int(line.split(" ")[-1])
        if acc >= condition:
            return acc
        else:
            return calculate(acc, line)
    elif ">" in line:
        condition = int(line.split(" ")[-1])
        if acc <= condition:
            return acc
        else:
            return calculate(acc, line)
    return calculate(acc, line)
    

for line in data.splitlines():
    key = decodeAcc(key, line)

print(key)
submit(key)