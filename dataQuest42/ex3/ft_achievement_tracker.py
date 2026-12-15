import random

achievements = ['Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor', 
                    'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme',
                    'Untouchable', 'Sharp Mind', 'Boss Slayer']
unique_achievements = set(achievements)

def gen_player_achievements():
    num_achievement = random.randint(1, 10)
    player_set = set(random.sample(achievements, num_achievement))
    return player_set

if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    print()
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print()
    print(f"All distinct achievements: {unique_achievements}")
    print()
    print(f"Common achievements: {alice.intersection(bob, charlie, dylan)}")
    print()
    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}")
    print()
    print(f"Alice is missing: {unique_achievements.difference(alice)}")
    print(f"Bob is missing: {unique_achievements.difference(bob)}")
    print(f"Charlie is missing: {unique_achievements.difference(charlie)}")
    print(f"Dylan is missing: {unique_achievements.difference(dylan)}")
