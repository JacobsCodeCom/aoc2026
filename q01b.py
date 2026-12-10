from aocd import submit, data

buckets = {}

for line in data.splitlines():
    buckets[line] = buckets.get(line, 0) + 1

lowestScore = [(0, 1000000), (0, 1000000), (0, 1000000)]

for key, value in buckets.items():
    for i in range(len(lowestScore)):
        if value < lowestScore[i][1]:
            lowestScore.insert(i, (key, value))
            lowestScore.pop()
            break

product = 1
for key, value in lowestScore:
    product *= int(key)

submit(product, part="b", day=1, year=2026)