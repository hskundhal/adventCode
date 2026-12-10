from math import isqrt
def part1():
    # This mountain pass is the only entrance to a large underground neutrino collector, and so the Elves made sure to put a dedicated train station here for easy neutrino transportation.
    # 
    # To access the facility, you need to know a special word which acts as the password for the pass. The pass password word used to be too easy to guess, so now the Elves instead generate it anticryptographically from a seed and some parameters (your puzzle input). Once generated, you can pass the pass password word challenge by passing the pass password word to the pass facility warden.
    # 
    # The seed is a small string of letters that act as the starting point for the string extension algorithm. The algorithm lets you generate a much longer string of letters from the seed. The parameters tell you which letters in the much longer string are the actual password.
    # 
    # The algorithm extends the seed into a much longer string over a series of steps. Each step takes the string from the previous step as input and produces a new, longer string. (On step 1, there is no previous step, and so its input is the seed.)
    # 
    # On each step N (starting with N=1), find the N letters that start from the Nth letter in the string, and copy those letters in the reverse order to the end of the string. So, step 1 would use just the first letter of the string, step 2 would use the 2 letters starting with the 2nd letter in the string, step 3 would use the 3 letters starting with the 3rd letter in the string, and so on.
    # 
    # For example, suppose you had the following situation:
    # 
    # Seed: abcde
    # Password start: 60
    # Password length: 8
    # First, use the algorithm to extend the seed until it is long enough to contain the password. In this diagram, ^ points at the letters that are about to be copied, and v points at where those letters ended up (in reverse order) after that step completed:
    # 
    # Step 1:
    # abcde
    # ^    v
    # abcdea
    # 
    # Step 2:
    # abcdea
    #  ^^   vv
    # abcdeacb
    # 
    # Step 3:
    # abcdeacb
    #   ^^^   vvv
    # abcdeacbedc
    # 
    # Step 4:
    # abcdeacbedc
    #    ^^^^    vvvv
    # abcdeacbedccaed
    # 
    # Step 5:
    # abcdeacbedccaed
    #     ^^^^^      vvvvv
    # abcdeacbedccaedebcae
    # 
    # Step 6:
    # abcdeacbedccaedebcae
    #      ^^^^^^         vvvvvv
    # abcdeacbedccaedebcaecdebca
    # 
    # Step 7:
    # abcdeacbedccaedebcaecdebca
    #       ^^^^^^^             vvvvvvv
    # abcdeacbedccaedebcaecdebcaaccdebc
    # 
    # Step 8:
    # abcdeacbedccaedebcaecdebcaaccdebc
    #        ^^^^^^^^                  vvvvvvvv
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
    # 
    # Step 9:
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
    #         ^^^^^^^^^                        vvvvvvvvv
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
    # 
    # Step 10:
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
    #          ^^^^^^^^^^                               vvvvvvvvvv
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
    # 
    # Step 11:
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
    #           ^^^^^^^^^^^                                       vvvvvvvvvvv
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
    # Once the string is long enough to contain the password, it can be read from the string based on the "Password start" and "Password length" parameters:
    # 
    # Password starting at 60th letter, 8 letters long:
    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
    #                                                            ^^^^^^^^
    # So, in this example, the password is dceacbed.
    # 
    # Using the seed, password start, and password length given to you by the Elves, what is the password?
    with open("input8.txt", "r") as f:
        lines = f.readlines()
    mydict = {}
    for line in lines:
        line = line.strip().split(':')
        # print(line) hnnrsmtrnbhrpsmh
        mydict[line[0]]=line[1]
    seed = mydict.get('Seed').strip()
    
    fulllength = int(mydict.get('Password start').strip())+ int(mydict.get('Password length').strip())
    print (fulllength)
    password = seed
    i = -1
    while len(password) < fulllength:
        i += 1
        password += password[i:i+i+1][::-1]
        print (i,password)
        
    print(password[int(mydict.get('Password start').strip())-1:fulllength-1])
        
        

def part2():
    # --- Part Two ---
    # The pass facility warden says the pass password word does not pass. The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:
    # 
    # You need to add 100000000000000 to the "Password start" value.
    # 
    # So, using the same example as before:
    # 
    # Seed: abcde
    # Password start: 60
    # Password length: 8
    # The actual password start value you would need to use in this example is 100000000000060. After running the string extension algorithm a bit longer, you can find the correct password in the extended string by looking at the 8 letters starting with the 100000000000060th letter: edebcaac.
    # 
    # Add 100000000000000 to your password start. What is the new password?
    with open("input8.txt", "r") as f:
        lines = f.readlines()
    mydict = {}
    for line in lines:
        line = line.strip().split(':')
        mydict[line[0]] = line[1]
    seed = mydict.get('Seed').strip()
    start = int(mydict.get('Password start').strip())+100000000000000
    length= int(mydict.get('Password length').strip())
    print (start)
    # 100,000,000,001,383 
    password = ''
    # step that produced it
    # n*(n+1)/2 + len(seed) = start
    # 4*n**2+4n +4= start*8 +4 (2n+1)**2 = start*8 +1  n = (sqrt(start*8 +1 )-1)//2
#     whats step before start position
    source=start-1
    for i in range(length):
        source=start-1+i
        while source >= len(seed):
            n =  (isqrt((source-len(seed))*8 +1 )-1)//2
            # print (n)
            offset = source - n*(n+1)//2 -len(seed)
        #   n+1 step will use chars n,n+1...2n-1,2n   n+1 letters
        # rev 2n,2n-1...n+1,n
            source = (2*n) - offset
        print(seed[source])
        password+=seed[source]
    print(password)
    

print("--- Part 1 ---")
# part1()

print("\n--- Part 2 ---")
part2()
