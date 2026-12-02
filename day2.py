from collections import Counter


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


#Part 2
new_order = []
#very ugly i know
r_count = input.count('r')
o_count = input.count('o')
y_count = input.count('y')
g_count = input.count('g')
b_count = input.count('b')
v_count = input.count('v')

new_order.append('r' * r_count)
new_order.append('v' * v_count)
new_order.append('b' * b_count)
new_order.append('g' * g_count)
new_order.append('y' * y_count)
new_order.append('o' * o_count)




result = "".join(new_order)

print(result)
print(calculate_distance(result))