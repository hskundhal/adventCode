import argparse
import os
import subprocess

TEMPLATE = '''def part1():
    with open("input{day}.txt", "r") as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        print(line)

def part2():
    with open("input{day}.txt", "r") as f:
        lines = f.readlines()
    for line in lines:
        line = line.strip()
        print(line)


print("--- Part 1 ---")
part1()

# print("\\n--- Part 2 ---")
# part2()
'''

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", required=True, help="Day number (e.g., 1)")
    args = parser.parse_args()
    day = args.d

    day_file = f"day{day}.py"
    input_file = f"input{day}.txt"

    created = []
    for filename, content in [(day_file, TEMPLATE.format(day=day)), (input_file, "")]:
        if os.path.exists(filename):
            print(f"{filename} already exists, skipping.")
        else:
            with open(filename, "w") as f:
                f.write(content)
            created.append(filename)

    if created:
        print(f"Created: {', '.join(created)}")
        subprocess.run(["git", "add"] + created)
        print(f"Added to git: {', '.join(created)}")
    else:
        print("Nothing to create.")

if __name__ == "__main__":
    main()
