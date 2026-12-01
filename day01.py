import utils
from collections import Counter

def part_one(contents):
    cnts = Counter()
    for num in contents:
        cnts[int(num)] += 1

    results = sorted(cnts.items(), key=lambda x: x[1], reverse=True)[:3]
    ids = [x[0] for x in results]
    return ids[0] * ids[1] * ids[2]


def part_two(contents):
    cnts = Counter()
    for num in contents:
        cnts[int(num)] += 1

    results = sorted(cnts.items(), key=lambda x: x[1], reverse=True)[-3:]
    ids = [x[0] for x in results]
    return ids[0] * ids[1] * ids[2]


contents = utils.get_contents('day01.txt')
print(part_one(contents))
print(part_two(contents))
