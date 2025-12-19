import queue
import sys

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


def count_paths(current, target, graph, memo):
    if current == target:
        return 1
    if current in memo:
        return memo[current]

    total = 0
    if current in graph:
        for neighbor in graph[current]:
            total += count_paths(neighbor, target, graph, memo)

    memo[current] = total
    return total


def part2():
    with open("input11.txt", "r") as f:
        lines = f.readlines()
    mydict = {}
    for line in lines:
        line = line.strip()
        if not line: continue
        key, values = line.split(":")
        values = values.strip().split()
        mydict[key] = values
      
    # Case 1: svr -> dac -> fft -> out
    paths_svr_dac = count_paths('svr', 'dac', mydict, {})
    paths_dac_fft = count_paths('dac', 'fft', mydict, {})
    paths_fft_out = count_paths('fft', 'out', mydict, {})
    
    total_case_1 = paths_svr_dac * paths_dac_fft * paths_fft_out
    
    # Case 2: svr -> fft -> dac -> out
    paths_svr_fft = count_paths('svr', 'fft', mydict, {})
    paths_fft_dac = count_paths('fft', 'dac', mydict, {})
    paths_dac_out = count_paths('dac', 'out', mydict, {})
    
    total_case_2 = paths_svr_fft * paths_fft_dac * paths_dac_out
    
    print(total_case_1 + total_case_2)


print("--- Part 1 ---")
part1()

print("\n--- Part 2 ---")
part2()
