def part1():
    # Maybe
    # there
    # 's a faster way to find what they'
    # re
    # looking
    # for: identify
    # the
    # three
    # most
    # common
    # IDs in the
    # list.
    with open("input1.txt", "r") as f:
        lines = f.readlines()
    mydict = {}
 
    for line in lines:
        line = int(line.strip())
        if line in mydict:
            mydict[line] += 1
           
        else:
            mydict[line] = 1
    sorted_list = (sorted( mydict.items(), key=lambda x:x[1], reverse=True))
    # print(sorted_list[:3])
    answer = 1
    for item in sorted_list[:3]:
        answer = item[0]*answer
        # print(item[0], answer)
    print(answer)

def part2():
    # What do you get if you multiply together the three IDs which appear least often?
    with open("input1.txt", "r") as f:
        lines = f.readlines()
    mydict = {}
    for line in lines:
        line = int(line.strip())
        if line in mydict:
           mydict[line] += 1
        else:
           mydict[line] = 1
    sorted_list = sorted(mydict.items(),key = lambda x:x[1])
    answer = 1
    for item in sorted_list[:3]:
        answer = answer * item[0]
    print (answer)
        
 # [-2:-5:-1]
 # 
 #  [start : stop : step]
 # 
 #  - start = -2 → start from 2nd last
 #  - stop = -5 → stop before 5th from end
 #  - step = -1 → go backwards


print("--- Part 1 ---")
part1()

print("\n--- Part 2 ---")
part2()
