import utils, math
from collections import Counter


def part_one(contents):
    cnts = Counter([int(num) for num in contents])

    results = cnts.most_common(3) # thanks for the reminder @shafe123
    return math.prod([x[0] for x in results])


def part_two(contents):
    cnts = Counter([int(num) for num in contents])
    results = cnts.most_common()[-3:]
    return math.prod([x[0] for x in results])


contents = utils.get_contents('day01.txt')
print(part_one(contents))
print(part_two(contents))
