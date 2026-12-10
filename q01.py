from aocd import submit

file = open("input.txt", "r")
listOfIds = []
buckets = {}
content = file.read()

for line in content.splitlines():
    buckets[line] = buckets.get(line, 0) + 1

highestScore = [(0, 0), (0, 0), (0, 0)]


for key, value in buckets.items():
    for i in range(len(highestScore)):
        if value > highestScore[i][1]:
            highestScore.insert(i, (key, value))
            highestScore.pop()
            break

print(highestScore)

product = 1
for key, value in highestScore:
    product *= int(key)

submit(product, part="a", day=1, year=2026)
print(product)

file.close()