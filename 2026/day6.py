from networkx import draw_networkx
from collections import deque

def part1():
    # There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.
    #
    # For example, suppose you had the following instruction manual:
    #
    # 7-8
    # 6-9,8
    # 1-4,6
    # 5-7,6,2
    # 9-2,4
    # 3-1
    # 8-3
    # Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" (but says nothing about whether lights 7, 6, or 2 are connected with each other). Connections aren't directional; 1-2 means the same thing as 2-1.
    #
    # Visually, the above example unfolds into the following shape:
    #
    # 4--9--2
    # |  |  |
    # 1--6--5
    # |  |  |
    # 3--8--7
    # To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. In the above example, the ID of the light in the middle of the grid is 6.
    #
    # Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?
    with open("input6.txt", "r") as f:
        lines = f.readlines()
    network = {}
    for line in lines:
        line = line.strip()
        # print(line)
        main,rest = line.split("-")
        rest = rest.split(",")

        # print(main, len(rest), rest)
        if main in network:
            network[main].update(rest)
        else:
            network[main] = set(rest)
    # print (network)
    oldnetwork = network.copy()
    for main,rest in oldnetwork.items():
        for i in rest:

            # print (main, network)
            if i in network:
                network[i].add(main)
            else:
                network[i] = {main}


    corners = dict()
    edges = dict()
    for main,rest in network.items():
        if len(rest) > 4:
            print("found edges more than 4", main, rest)
            break
        elif len(rest) == 2:
            # print("corner",main,rest)
            corners[main] =rest
            # print (main, len(rest), max,rest)
        elif len(rest) == 3:
            edges[main] = rest
        elif len(rest) <= 1:
            print("single edge", main,rest)
        elif len(rest) == 4:
            continue
        else:
            print("unknown", main, rest)
    # print (corners)
    distances = {node: [] for node in network }
    for corner in corners:
        queue = deque([corner])
        distance = {corner: 0}
        while queue:
            cur = queue.popleft()
            for nxt in network[cur]:
                if nxt not in distance:
                    distance[nxt] = int(distance[cur])+1
                    queue.append(nxt)
        for n,d in distance.items():
            distances[n].append(d)

    for n,d in distances.items():
        mind = min(d)
        maxd = max(d)
        if mind == maxd:
            print ( n,d)







    return network



def part2():
    with open("input6.txt", "r") as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        print(line)



import networkx as nx
import matplotlib.pyplot as plt


def draw_network(network):
    G = nx.Graph(network)  # Directly converts your dict of sets into a graph

    plt.figure(figsize=(10, 10))
    # spring_layout naturally untangles grids into a rectangular shape
    pos = nx.spring_layout(G, seed=42, iterations=200)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=500,
        node_color="lightblue",
        font_size=2,
        font_weight="bold",
        edge_color="gray"
    )
    plt.title(f"Light Network ({G.number_of_nodes()} nodes, {G.number_of_edges()} edges)")
    plt.show()

print("--- Part 1 ---")
# draw_network(part1())
part1()
# print("\n--- Part 2 ---")
# part2()
