import utils

def part_one():
    letter_idx = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    contents = utils.get_contents(2, sample=False)
    moves = contents[0]
    total, cur_idx = 0, 0
    for move in moves:
        tgt_idx = letter_idx[move]
        if tgt_idx > cur_idx:
            d = tgt_idx - cur_idx
        elif tgt_idx < cur_idx:
            d = 6 - (cur_idx - tgt_idx)
        else:
            d = 6

        total += d
        cur_idx = tgt_idx

    return total

print(part_one())

def part_two():
    letter_idx = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    contents = utils.get_contents(2, sample=False)
    moves = contents[0]
    total, cur_idx = 0, 0
    for move in moves:
        tgt_idx = letter_idx[move]
        if tgt_idx > cur_idx:
            d = tgt_idx - cur_idx
        elif tgt_idx < cur_idx:
            d = (tgt_idx - cur_idx) % 6
        else:
            d = 6

        total += d
        cur_idx = tgt_idx

    return total
