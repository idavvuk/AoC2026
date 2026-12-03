
#Part 1
with open('input_day3.txt') as file:
    input = [line.rstrip() for line in file]

print(input)

test = ['#...#', '.....', '.....', '.....', '#...#']

def count_squares(grid):
    count = 0
    for r in range(0,len(grid)): 
        for c in range(0,len(grid[0])):
            if grid[r][c] == '#':
                space_b = len(grid) - 1 - r
                space_r = len(grid[0]) - 1 - c
                for s in range(1, min(space_b, space_r) + 1):
                    if grid[r][c + s] == '#' and grid[r + s][c] == '#' and grid[r + s][c + s] == '#':
                        count += 1
    return count

print(count_squares(input))

#Part 2
def trees(grid):
    positions = set() 
    for r in range(0,len(grid)): 
            for c in range(0,len(grid[0])):
                if grid[r][c] == '#':
                    positions.add((r,c))
    return positions 

def count_squares2(grid):
    count = 0
    positions = trees(grid)
    for position1 in positions:
        for position2 in positions:
            dr = position2[0] - position1[0]
            dc = position2[1] - position1[1]
            if dr < 0 or dc < 1:
                continue
            tr = dc 
            tc = -dr 
            corner3 = (position2[0] + tr, position2[1] + tc)
            corner4 = (position1[0] + tr, position1[1] + tc)
            if corner3 in positions and corner4 in positions:
                count += 1
    return count

print(count_squares2(input))

    