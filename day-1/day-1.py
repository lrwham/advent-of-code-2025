def parse_input(filename):
    """Read input file and parse each line into tuples of (direction, distance)."""
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    directions = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        direction = line[0]  # First character is L or R
        distance = int(line[1:])  # Remaining characters are the distance
        directions.append((direction, distance))
    
    return directions

def count_visitations(starting_position, directions):
    """Count how many times the target dial position is visited."""
    visitations = 0
    position = starting_position
    for direction, distance in directions:
        if direction == 'L':
            position = position - distance
        else:
            position = position + distance

        if position % 100 == 0:
            visitations = visitations + 1

    return visitations

def count_passes(starting_position, directions):
    """Count how many times the target dial position is passed."""
    passes = 0
    position = starting_position
    last_direction = None

    for direction, distance in directions:

        if direction == 'L':
            distance = -1 * distance
        else:
            pass

        while distance > 0:
            position = position + 1
            distance = distance - 1
            if position == 100:
                passes = passes + 1
                position = 0
        while distance < 0:
            position = position - 1
            distance = distance + 1
            if position == 0:
                passes = passes + 1
            if position == -1:
                position = 99

    return passes



if __name__ == "__main__":
    # Parse the input file
    input_file = "test_input"
    directions = parse_input(input_file)
    visitations = count_visitations(50, directions)
    assert visitations == 3

    input_file = "input"
    directions = parse_input(input_file)
    visitations = count_visitations(50, directions)
    print(visitations)

    input_file = "test_input"
    directions = parse_input(input_file)
    passes = count_passes(50, directions)
    assert passes == 6, f"Expected 6 but got {passes}"

    input_file = "alt_input"
    directions = parse_input(input_file)
    passes = count_passes(50, directions)
    print(passes)

    input_file = "input"
    directions = parse_input(input_file)
    passes = count_passes(50, directions)
    print(passes)