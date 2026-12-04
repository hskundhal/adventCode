def part1():
    # The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
    # The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.
    # 
    # For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    # ^ initial robot position
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    #  ^ robot travels distance 1 to next orange waypoint
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    #     ^ robot travels distance 3 to next blue waypoint
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    #           ^ robot travels distance 6 to next blue waypoint
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    #            ^ robot travels distance 1 to next violet waypoint
    # 
    # roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    #                 ^ robot travels distance 5 to next blue waypoint
    # After these instructions, the robot has traveled a total distance of 16.
    # 
    # Here are a few more examples:
    # 
    # A robot with program roygbv would travel a total distance of 11.
    # A robot with program vbgyor would travel a total distance of 30.
    # A robot with program vvvvvv would travel a total distance of 35.
    # However, the robot's actual program is much longer. Starting at a red waypoint, what distance would the program cause the robot to travel?
    with open("input2.txt", "r") as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        print(line)
    currentword = 'r'
    distance = 0
    colors = "roygbv"
    for word in line:
        if word == currentword:
            distance += 6
            continue
        else:
            distance += (colors.index(word)-colors.index(currentword))%6
            currentword = word
    print(distance)
def part2():
    # So, your job is to rearrange the colors in the robot's program so that each color causes the robot to move as far as possible. For example, suppose the robot had an initial program of rybryb:
    # 
    # The robot starts at a red waypoint.
    # The first instruction in the rearranged program could be r (distance 6), y (distance 2), or b (distance 4), so the first instruction should be r.
    # The next instruction could again be r (distance 6), y (distance 2), or b (distance 4), so the next instruction should be r.
    # Next, there are no more r instructions left to use; the options are y (distance 2) or b (distance 4). So, the next instruction should be b.
    # Now, the options are b (distance 6) or y (distance 4), so the next instruction should again be b.
    # Finally, the only instructions left are all y, so the last two instructions will both be y (distance 4, then distance 6).
    # So, the program rybryb could be rearranged into rrbbyy, giving a total distance of 32.
    # 
    # Here are a few more examples:
    # 
    # The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
    # The program groovyyoyo could be rearranged for a total distance of 55.
    # The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
    # Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?
    with open("input2.txt", "r") as f:
        lines = f.readlines()
    order = 'rvbgyo'
    colours = 'roygbv'
    for line in lines:
        line = line.strip()
        sortedline = sorted(line,key=lambda x: order.index(x) )
    distance = 0 
    currentword = 'r'
    for word in sortedline:
        if currentword == word:
            distance += 6
            continue
        else:
            distance += (colours.index(word)-colours.index(currentword))%6 
            currentword = word
    print(distance)


print("--- Part 1 ---")
part1()

print("\n--- Part 2 ---")
part2()
