import itertools
import re
def part1():
    with open("input10.txt","r") as f:
        lines = f.readlines()
    # print(lines)
    result = 0
    for line in lines:
        line = line.strip()
        match = re.match(r'\[(.*)] (.*) {(.*)}', line)
        lights,buttonstr,c = match.groups()
        # print(lights,buttonstr,c)
        initLights = [0]* len(lights)
        # print(initLights)
        lightsOn = [1 if c == '#' else 0 for c in lights]
        # print(lightsOn)
        buttoncombo = 1
        buttons = []
        buttonNew = buttonstr.split(" ")
        for each in buttonNew:
            each = str(each).strip("()").split(",")
            buttons.append([int(x) for x in each])
        # print(buttons)
        notout = True
        for k in range(1,len(buttons)):
            if notout:
                for combos in itertools.combinations(buttons,k):
                    # print(combos)
                    lightc = initLights.copy()
                    for button in combos:
                        for lightindex in button:
                            lightc[int(lightindex)] ^= 1
                    if lightc == lightsOn:
                        print(lightc, k)
                        result += k
                        notout = False
                        break
    
    print(result)

def part2():
    with open("input10.txt", "r") as f:
        lines = f.readlines()
    result = 0
    for line in lines:
        line = line.strip()
        match = re.match(r'\[(.*)\] (.*) \{(.*)\}',line)
        lights, buttonstr, jolts = match.groups()
        jolts = [int(x) for x in jolts.split(",")]
        print(jolts)
        startjolts = [0]*len(lights)
        buttons = []
        for button in buttonstr.split(" "):
            
            match = re.match(r'\((.*)\)',button)
            j = match.groups()
            button = [int(x) for x in j[0].split(",")]
            buttons.append(button)
        
        k = 1
        notout = True
        for k in range(1,len(buttons)*len(buttons)):
            for combos in itertools.combinations(buttons,k):
                if notout :
                    initjolts = startjolts.copy()
                    for button in combos:
                        for switch in button:
                            initjolts[switch] += 1
                    if initjolts == jolts:
                        print("match ",k, initjolts, jolts)
                        result += k
                        notout = False
                        break
                
        print(result)
# part1()

part2()