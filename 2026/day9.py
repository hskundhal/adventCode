from collections import deque
def part1():
    # Fortunately, the Elves already have a complete map of the region managed by each group of robots (your puzzle input). Regions are separated by blank lines; each region consists of paths (.), crystals (#), robots (@), and shelters (S). (Robots are shown in their starting position; each robot starts on a path tile.) For example:
    # 
    # ###################
    # #@#...#@....#@....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # #########################
    # #@..#.#@....#@..#.#@....#
    # #.###.#.#####.#.#.#####.#
    # #.....#.#...#.#.#.#.#...#
    # #####.#.#.###.###.#.#.###
    # #....S#....S#....S#....S#
    # #########################
    # 
    # #########################
    # #@..#...#@....#.#@......#
    # #.#.#.#.#.#####.#.#.#####
    # #.#...#.#.#.....#.#.....#
    # #.#######.#.###.#.#####.#
    # #...#...#.#...#.#.#...#.#
    # #.#.#.###.###.#.#.###.#.#
    # #.#....S#.....#S#...#..S#
    # #########################
    # As many times as you need to, you can send any single robot an instruction to move up, down, left, or right. For each region, you need to determine the fewest instructions required to move all robots onto a shelter. Robots may only occupy paths or shelters; they will never move onto crystals, as doing so would disrupt them. Two robots may not simultaneously occupy the same path or shelter.
    # 
    # Consider the first region in the above example:
    # 
    # ###################
    # #@#...#@....#@....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # This region contains three robots and three shelters. The fewest instructions required to place all three robots in separate shelters is 28; one way to do this is:
    # 
    # The leftmost robot can move to a shelter in 8 instructions: DDDDRRRR
    # The middle robot can move to a shelter in 8 instructions: RRRRDDDD
    # The last robot can move to a shelter in 12 instructions: DDDDRRUURRDD
    # The second region contains four robots. The fewest instructions required to place all four robots in shelters is 36.
    # 
    # The third region contains three robots. The fewest instructions required to place all three robots in shelters is 48.
    # 
    # Due to issues with signal interference, the Elves need to know what you get if you multiply together the minimum instructions required for each region. In this example, this product is 28 * 36 * 48 = 48384.
    # 
    # For each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?
    with open("input9.txt", "r") as f:
        lines = f.readlines()
    inputs =[[]]
    inputs.append([])
    i = 0
    for line in lines:
        line = line.strip()
        if len(line) == 0:
            i += 1
            inputs.append([])
            continue
        inputs[i].append(line)
    regions = len(inputs)-1
    finalanswer = 1
    for r in range(regions):
        region = inputs[r]
        rows = len(region)
        columns = len(region[0])
        robots = []
        spaces = set()
        shelters = set()
        for r in range(rows):
            for c in range(columns):
                if region[r][c] == '@':
                    robots.append((r,c))
                elif region[r][c] == '.':
                    spaces.add((r,c))
                elif region[r][c] == 'S':
                    shelters.add((r,c))
        # print(robots)
        # print (shelters)
        # print(spaces)
        roboshelter = {}
        for b in robots:
            # print('robot',b)
            dist = {b:0}
            shelterdistance = []
            queue = deque([b])
            while queue:
                r,c = queue.popleft()
                for dr,dc in [(-1,0),(0,-1),(1,0),(0,1)]:
                    nr,nc = r+dr,c+dc
                    if (nr,nc) in spaces and (nr,nc) not in dist:
                        dist[(nr,nc)] = dist[(r,c)]+1
                        queue.append((nr,nc))
                    if (nr,nc) in shelters and (nr,nc) not in dist:
                        shelterdistance.append(((nr,nc),dist[(r,c)]+1))
                        # print(shelterdistance)
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        queue.append((nr, nc))
                
            roboshelter[b]=shelterdistance
        print(roboshelter)
        reganswer = set(())
        reganswer1 = 0
        for rob, shel in roboshelter.items():
            if len(shel) == 1:
                reganswer.add(shel[0])
            elif len(shel) > 1:
                print('double shelters')
                for shels in shel:
                    if shels not in reganswer:
                        reganswer.add(shels)
            else:
                print('no shelter')
        for k in reganswer:
            reganswer1+=k[1]
        print (reganswer1)
        finalanswer*=reganswer1
    print(finalanswer)
    # print(regions)
    # print (inputs)

    input
def part2():
    with open("input9.txt", "r") as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        print(line)
 

print("--- Part 1 ---")
part1()

# print("\n--- Part 2 ---")
# part2()
