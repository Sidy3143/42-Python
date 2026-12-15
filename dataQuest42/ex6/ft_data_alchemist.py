import random

if __name__ == "__main__":
    initial_list = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    capitalised = [name.capitalize() for name in initial_list]
    only_capitalised = [name for name in initial_list if name.capitalize() == name]
    print(f"Initial list of players: {initial_list}")
    print(f"New list with all names capitalized: {capitalised}")
    print(f"New list of capitalized names only: {only_capitalised}")
    mydict = {k: random.randint(1, 1000) for k in capitalised}
    print(f"Score dict: {mydict}")
    avg = round(sum(list(mydict.values())) / len(mydict), 2)
    print(f"Score average is {avg}")
    high_scores = {k: random.randint(int(avg), 1000) for k in capitalised}
    print(f"High scores: {high_scores}")
