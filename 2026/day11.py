# They do have a backup copy of the warehouse logistics software (your puzzle input), but no computer to run it on. Fortunately, he does remember that the official North Pole hard copy of pi is item number 2026. You should be able to feed that item number into the software to get the location of pi.
# 
# The logistics software runs on a computer that has only a single register called the accumulator, or acc for short. The software is written in a simple but unusual assembly language which only has two instructions:
# 
# acc = acc + X takes the current value of the accumulator, adds X to it, and stores the result back into the accumulator.
# acc = X - acc takes the value X, subtracts the value of the accumulator from it, and stores the result into the accumulator.
# So, if the accumulator contains 11, the instruction acc = acc + -3 would change the accumulator to 8. After that, the instruction acc = 93 - acc would change the accumulator to 85.
# 
# Optionally, any instruction can be modified by a single conditional expression which appears after the instruction. This condition can be in one of two forms:
# 
# ... if acc < Y means the instruction is only run if the accumulator's value is less than Y.
# ... if acc > Y means the instruction is only run if the accumulator's value is greater than Y.
# So, if the accumulator starts with the value 90, running the instruction acc = acc + 10 if acc < 100 would change the accumulator to 100. If the same instruction were run a second time, it would do nothing, leaving 100 in the accumulator.
# 
# For example, suppose you had the following logistics software:
# 
# acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359
# To run the program, initialize the accumulator to the item number of the item you would like to locate, 2026. Then, execute each instruction from top to bottom. Afterward, the accumulator will contain the ID of the location where that item is stored.
# 
# In the above example, running the logistics software on item number 2026 produces a location ID of 3545.
# 
# What location ID does the logistics software report for item number 2026?
def part1(n):
    with open("input11.txt", "r") as f:
        lines = f.read().splitlines()
    for line in lines:
        line = line.strip()
        # print(line)
        statement = line
        valid = True
        
        if  ' if ' in line:
            statement,condition = line.split(' if ')
            c =condition.split(' ')
            
            if eval(f'{n} {c[1]} {c[2]}'):
                valid = True
                # print('passed', n, c)
            else:
                valid = False
                # print('failed',n,c)
        if valid:
            s = statement.split(' = ')
            acc = n
            n = eval(f'{s[1]}')
            # print(acc, n)
        # print(line)
    print(n)
                
def part2():
    with open("input11.txt", "r") as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        print(line)


print("--- Part 1 ---")
part1(2026)

# print("\n--- Part 2 ---")
# part2()
