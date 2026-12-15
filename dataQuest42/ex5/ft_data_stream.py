import typing
import random

players = ["alice", "bob", "dylan", "charlie"]
actions = ["run", "eat", "sleep", "grab", "move", "climb", "swim"]
def gen_event():
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(generated):
    while generated:
        index = random.randint(0, len(generated) - 1)
        removed = generated.pop(index)
        print(f"Got event from list: {removed}")
        yield generated


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    event = gen_event()
    for i in range(1000):
        obj = next(event)
        print(f"Event {i}: Player {obj[0]} did action {obj[1]}")
    generated = []
    for i in range(10):
        generated.append(next(event))
    print(f"Built list of 10 events: {generated}")
    for i in range(10):
        event = consume_event(generated)
        print(f"Remains in list: {next(event)}")
