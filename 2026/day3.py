def part1():
    # The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.
    # 
    # That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).
    # 
    # The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.
    # 
    # For example, each of these small maps contains one square:
    # 
    # #...#
    # .....
    # .....
    # .....
    # #...#
    # .#..#
    # .....
    # .....
    # .#..#
    # .....
    # .....
    # .....
    # .##..
    # .##..
    # .....
    # #.###
    # .##.#
    # ##.##
    # .#.#.
    # .##.#
    # These maps each contain two squares:
    # 
    # #..#
    # .##.
    # .##.
    # #..#
    # #...#
    # .....
    # ..#.#
    # .....
    # #.#.#
    # #...#..
    # .......
    # ..#...#
    # .......
    # #...#..
    # .......
    # ..#...#
    # .##..
    # .##.#
    # .....
    # #.##.
    # ..##.
    # This map contains 5 squares (four small and one large):
    # 
    # #.#.#
    # .....
    # #.#.#
    # .....
    # #.#.#
    # This map contains 30 squares:
    # 
    # #####
    # #####
    # #####
    # #####
    # #####
    # Analyze your map of all the trees in the area. How many squares does the map contain?
    with open("input3.txt", "r") as f:
        lines = f.read().strip().split('\n')
    rows= len(lines)
    cols = len(lines[0])
    print(rows,cols)
    result = 0
    for row in range(rows):
        for col in range(cols):
            if lines[row][col] == '#':
                for side in range(cols-col-1):
                    if col+1+side < cols and row+1+side < rows:
                        if lines[row][col+1+side]=='#' and \
                                lines[row+1+side][col]=='#' and \
                                lines[row+1+side][col+1+side]=='#':
                            result += 1
    print(result)

def part2():
    # --- Part Two ---
    # As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!
    # 
    # Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:
    # 
    # #...#
    # .....
    # .....
    # .....
    # #...#
    # .#...
    # ....#
    # .....
    # #....
    # ...#.
    # ..#..
    # .....
    # #...#
    # .....
    # ..#..
    # ....#..
    # .......
    # #......
    # .......
    # ......#
    # .......
    # ..#....
    # These maps each contain 6 squares (four small squares, a medium square, and a large square):
    # 
    # #..#..#
    # .......
    # .......
    # #..#..#
    # .......
    # .......
    # #..#..#
    # ..#....
    # ....#..
    # .#....#
    # ...#...
    # #....#.
    # ..#....
    # ....#..
    # This map contains 5 squares:
    # 
    # #.###
    # .##.#
    # ##.##
    # .#.#.
    # .##.#
    # This map contains 196 squares:
    # 
    # #######
    # #######
    # #######
    # #######
    # #######
    # #######
    # #######
    # Analyze your map again. Allowing for rotated squares, how many squares does the map contain?
    with open("input3.txt", "r") as f:
        lines = f.read().strip().split('\n')
    rows= len(lines)
    cols = len(lines[0])
    # print(rows,cols)
    result = 0
    onlytrees = set()
    # fast in checks, which sets do in O(1) vs O(n)
    #    for lists.
    for row in range(rows):
        for col in range(cols):
            if lines[row][col] == '#':
                onlytrees.add((row,col))
    # print(onlytrees)
    for r,c in onlytrees:
        for dr in range(rows):
            for dc in range(1,cols):
                # if dr == 0 and dc == 0:
                #     continue
                if (r+dr,c+dc) in onlytrees and \
                        (r+dr+dc,c+dc-dr) in onlytrees and \
                        (r+dr+dc-dr,c+dc-dr-dc) in onlytrees:
                    result+=1
                    
    print(result)               
print("--- Part 1 ---")
part1()

print("\n--- Part 2 ---")
part2()
