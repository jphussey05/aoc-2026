def get_contents(filename):
    with open(filename) as fin:
        contents = [line.strip() for line in fin]

    return contents

