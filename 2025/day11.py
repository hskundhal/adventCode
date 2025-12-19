import queue


def part1():
    with open("input11.txt", "r") as f:
        lines = f.readlines()
    mydict = {}
    for line in lines:
        line = line.strip()
        # print(line)
        start = 'you'
        key, values = line.split(":")
        # print(key, values)
        values = values.strip().split(' ')
        mydict[key]= values
    print (mydict)
    myqueue = queue.Queue()
    myqueue.put(start)
    totalpaths = 0
    while not myqueue.empty():
        start = myqueue.get()
        next = mydict[start]
        for values in next:
            if values == 'out':
                totalpaths += 1
                continue
            myqueue.put(values)
    print(totalpaths)
        
            


print("--- Part 1 ---")
part1()

# print("\n--- Part 2 ---")
# part2()