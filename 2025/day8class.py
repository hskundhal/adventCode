import math
import itertools
from collections import defaultdict


def calculate_distance_3d(p1, p2):

    return math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2 + (p2[2] - p1[2]) ** 2)


def parse_input(filename="input8.txt"):
    points = []
    with open(filename) as f:
        for line in f:
            points.append(tuple(map(int, line.strip().split(','))))  # map str to int and convert to tuple
    return points


class UnionFind:
 

    def __init__(self, points):
        self.parent = {point: point for point in points}
        self.size = {point: 1 for point in points}

    def find(self, point):
        if self.parent[point] == point:
            return point
        # Path compression for efficiency
        self.parent[point] = self.find(self.parent[point])
        return self.parent[point]

    def union(self, p1, p2):
        
        root1 = self.find(p1)
        root2 = self.find(p2)
        if root1 != root2:
            if self.size[root1] < self.size[root2]:
                root1, root2 = root2, root1
            self.parent[root2] = root1
            self.size[root1] += self.size[root2]
            return True
        return False

    def __str__(self):
        
        circuits = defaultdict(list)
        for point in self.parent:
            root = self.find(point)
            circuits[root].append(point)

        output = ["Current Circuits:"]
        for root, members in circuits.items():
            members.sort()
            output.append(f"  - Circuit with root {root} (size {len(members)}): {members}")
        return "\n".join(output)


def main():
    points = parse_input()
    distance_map = {}
    for p1, p2 in itertools.combinations(points, 2):
        dist = calculate_distance_3d(p1, p2)
        distance_map[(p1, p2)] = dist  # dict key cannot be list
    sorted_distances = sorted(distance_map.items(), key=lambda item: item[1])  # sort dict and ret list

    uf = UnionFind(points)
    print(uf)

    connections_made = 0
    for (p1, p2), dist in sorted_distances:
        if connections_made >= 9:
            break
        if uf.union(p1, p2):
            connections_made += 1

    circuit_sizes = defaultdict(int)
    for point in points:
        root = uf.find(point)
        circuit_sizes[root] += 1

    sizes = sorted(circuit_sizes.values(), reverse=True)

    if len(sizes) >= 3:
        result = sizes[0] * sizes[1] * sizes[2]
        print(f"The sizes of the three largest circuits are: {sizes[0]}, {sizes[1]}, {sizes[2]}")
        print(f"The product of the three largest circuit sizes is: {result}")
    else:
        print("There are fewer than three circuits.")
    print(uf)


if __name__ == "__main__":
    main()
