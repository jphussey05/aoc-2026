def get_contents(day:int, sample=True):
    filename = f'day{day:02}.txt' if not sample else f'day{day:02}_sample.txt'
    with open(f'data/{filename}') as fin:
        contents = [line.strip() for line in fin]

    return contents

