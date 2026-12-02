waypoints = ['r', 'o', 'y', 'g', 'b', 'v']



with open('input_day2.txt', 'r') as f: 
    input = f.read()


def calculate_distance(program):
    current_pos = waypoints.index('r') #starting point
    total_distance = 0
    for i in program:
        next_pos = i
        steps = (waypoints.index(next_pos) - current_pos) % len(waypoints)
        if steps == 0: 
            total_distance += len(waypoints)
        else: 
            total_distance += steps
        current_pos = waypoints.index(next_pos)
    return total_distance


print(calculate_distance(input))
