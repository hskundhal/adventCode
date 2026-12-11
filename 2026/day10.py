from collections import deque
import heapq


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
    with open("input10.txt", "r") as f:
        lines = f.readlines()
    inputs = [[]]
    inputs.append([])
    i = 0
    for line in lines:
        line = line.strip()
        if len(line) == 0:
            i += 1
            inputs.append([])
            continue
        inputs[i].append(line)
    regions = len(inputs) - 1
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
                    robots.append((r, c))
                elif region[r][c] == '.':
                    spaces.add((r, c))
                elif region[r][c] == 'S':
                    shelters.add((r, c))
        # print(robots)
        # print (shelters)
        # print(spaces)
        roboshelter = {}
        for b in robots:
            # print('robot',b)
            dist = {b: 0}
            shelterdistance = []
            queue = deque([b])
            while queue:
                r, c = queue.popleft()
                for dr, dc in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if (nr, nc) in spaces and (nr, nc) not in dist:
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        queue.append((nr, nc))
                    if (nr, nc) in shelters and (nr, nc) not in dist:
                        shelterdistance.append(((nr, nc), dist[(r, c)] + 1))
                        # print(shelterdistance)
                        dist[(nr, nc)] = dist[(r, c)] + 1
                        queue.append((nr, nc))

            roboshelter[b] = shelterdistance
        # print(roboshelter)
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
            reganswer1 += k[1]
        # print (reganswer1)
        finalanswer *= reganswer1
    print(finalanswer)
    # print(regions)
    # print (inputs)

    input


def part2():
    # --- Part Two ---
    # Unfortunately, transmitting the instruction sequences you've proposed would generate too much interference and risk destabilizing the time crystals.
    # 
    # There is an alternative that could reduce the amount of transmitted data, but it's experimental and harder to use: broadcast mode.
    # 
    # In broadcast mode, you can no longer send instructions to a single robot. Instead, you can only send an instruction to all robots in a group. So, if you send a group an instruction to move right, every robot in the group will move right if it is able to do so (and will otherwise do nothing).
    # 
    # For each group, you need to find the minimum number of instructions required so that every robot is in a shelter at the same time. Robots don't all need to enter the shelter at the same time; robots can wait in shelters while other robots in the group finish their journey. However, robots still follow instructions while in a shelter; if a robot is in a shelter but receives an instruction it can follow, it will leave the shelter, and will need to be instructed to return to it.
    # 
    # Using broadcast mode, the group of robots in the first region of the above example can be moved into shelters after only 21 instructions. One way to achieve this is via RRRRDLLLLDDDDRRUURRDD:
    # 
    # Initial state:
    # ###################
    # #@#...#@....#@....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 1 (right):
    # ###################
    # #@#...#.@...#.@...#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 2 (right):
    # ###################
    # #@#...#..@..#..@..#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 3 (right):
    # ###################
    # #@#...#...@.#...@.#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 4 (right):
    # ###################
    # #@#...#....@#....@#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 5 (down):
    # ###################
    # #.#...#.....#....@#
    # #@#.#.#.###@#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 6 (left):
    # ###################
    # #.#...#.....#...@.#
    # #@#.#.#.###@#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 7 (left):
    # ###################
    # #.#...#.....#..@..#
    # #@#.#.#.###@#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 8 (left):
    # ###################
    # #.#...#.....#.@...#
    # #@#.#.#.###@#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 9 (left):
    # ###################
    # #.#...#.....#@....#
    # #@#.#.#.###@#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 10 (down):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#@#####
    # #@..#.#.#.#@#.#...#
    # #.#####.#.#.#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 11 (down):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#@#...#
    # #@#####.#.#@#.#.#.#
    # #....S#...#S#...#S#
    # ###################
    # 
    # After instruction 12 (down):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#@#.#.#
    # #@...S#...#@#...#S#
    # ###################
    # 
    # After instruction 13 (down):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #@...S#...#@#@..#S#
    # ###################
    # 
    # After instruction 14 (right):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #.@..S#...#@#.@.#S#
    # ###################
    # 
    # After instruction 15 (right):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #..@.S#...#@#..@#S#
    # ###################
    # 
    # After instruction 16 (up):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#@#.#@#.#
    # #..@.S#...#S#...#S#
    # ###################
    # 
    # After instruction 17 (up):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#@#.#@..#
    # #.#####.#.#.#.#.#.#
    # #..@.S#...#S#...#S#
    # ###################
    # 
    # After instruction 18 (right):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#@#.#.@.#
    # #.#####.#.#.#.#.#.#
    # #...@S#...#S#...#S#
    # ###################
    # 
    # After instruction 19 (right):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#@#.#..@#
    # #.#####.#.#.#.#.#.#
    # #....@#...#S#...#S#
    # ###################
    # 
    # After instruction 20 (down):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#@#.#.#@#
    # #....@#...#S#...#S#
    # ###################
    # 
    # After instruction 21 (down):
    # ###################
    # #.#...#.....#.....#
    # #.#.#.#.###.#.#####
    # #...#.#.#.#.#.#...#
    # #.#####.#.#.#.#.#.#
    # #....@#...#@#...#@#
    # ###################
    # In the second region of the example, the fewest instructions required to place all four robots in shelters is 16; one way to do this is by broadcasting the instruction sequence DDRRRRDDLLDRDRRR.
    # 
    # In the third region of the example, the fewest instructions required to place all three robots in shelters is 34; one way to do this is by broadcasting the instruction sequence RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD.
    # 
    # Using broadcast mode, for each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?
    with open("input10.txt", "r") as f:
        lines = f.readlines()
    i = 0
    regions = []
    regions.append([])
    for line in lines:
        line = line.strip()
        # print(line)
        if len(line) == 0:
            i += 1
            regions.append([])
            continue
        regions[i].append(line)
    sets = []
    for region in regions:
        robots = []
        shelters = set()
        spaces = set()
        for r in range(len(region)):
            for c in range(len(region[0])):
                if region[r][c] == '@':
                    robots.append((r, c))
                elif region[r][c] == '.':
                    spaces.add((r, c))
                elif region[r][c] == 'S':
                    shelters.add((r, c))
        # print(region)
        queue = deque()
        dist = {}
        for s in shelters:
            dist[s] = 0
            queue.append(s)
        while queue:
            # print (queue)
            r, c = queue.popleft()
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                sr, sc = r + dr, c + dc
                if (sr, sc) in spaces or (sr, sc) in shelters or (sr, sc) in robots:
                    if (sr, sc) not in dist:
                        dist[(sr, sc)] = dist[(r, c)] + 1
                        queue.append((sr, sc))
        # print(dist)
        curInstructionMax = 0
        for l in robots:
            if dist[l] > curInstructionMax:
                curInstructionMax = dist[l]
        steps = 0
        queue = [(curInstructionMax, steps, tuple(robots))]
        best = {tuple(robots): 0}

        # using heap to have auto sorting for min instructions 
        while queue:
            maxinstructions, steps, rs = heapq.heappop(queue)
            if rs in best:
                if steps > best[rs]:
                    continue
            valid = True
            for rob in rs:
                if rob not in shelters:
                    valid = False
                    break
            if valid:
                # print(steps)
                sets.append(steps)
                break
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                new1 = []
                for r, c in rs:
                    new = (r, c)
                    sn = (r + dr, c + dc)
                    if sn in spaces or sn in shelters or sn in robots:
                        new = sn
                    new1.append(new)
                new1 = tuple(new1)
                if new1 in best:
                    if steps + 1 < best[new1]:
                        best[new1] = steps + 1
                    else:
                        continue
                else:
                    best[new1] = steps + 1
                maxinst = 0
                for p in new1:
                    if maxinst < dist[p]:
                        maxinst = dist[p]
                heapq.heappush(queue, (maxinst + steps + 1, steps + 1, new1))
    answer = 1
    for steps in sets:
        answer *= steps
    print(answer)


print("--- Part 1 ---")
part1()

print("\n--- Part 2 ---")
part2()
