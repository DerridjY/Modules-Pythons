import random
import time
print("=== Game Data Stream Processor ===")


def data_stream(n):
    players = ["alice", "bob", "charlie", "lenny", "felix", "justin"]
    action = ["killed monster", "found treasure", "leveled up"]
    for i in range(n):
        event = {
            "player": random.choice(players),
            "level": random.randint(1, 20),
            "action": random.choice(action)
        }
        yield (event)


def do_event(n):
    high_level_player = 0
    treasure_ev = 0
    leveled_up = 0
    print(f"Processing {n} game events...")
    i = 1
    start = time.time()
    for event in data_stream(n):
        print(f"Event {i}: Player {event['player']} ", end="")
        i += 1
        print(f"(level {event['level']}) {event['action']}")
        if event["level"] >= 10:
            high_level_player += 1
        if event['action'] == 'found treasure':
            treasure_ev += 1
        if event["action"] == 'leveled up':
            leveled_up += 1
    end = time.time()
    duration = end - start
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {i - 1}")
    print(f"Hight-level players (10+): {high_level_player}")
    print(f"Treasure events: {treasure_ev}")
    print(f"Level-up events: {leveled_up}")
    print("\nMemory usage: Constant (streaming)")
    print(f"Processing time: {duration:.3f} seconds")


do_event(200)
print("\n=== Generator Demonstration ===")


def fibonnacci(numb):
    a, b = 0, 1
    while (a <= numb):
        yield a
        a, b = b, a + b


fibo = fibonnacci(34)
print("Fibonnaci sequence (first 10): ", end="")
for num in fibo:
    print(f"{num}", end=" ")
print()


def isprime(numb):
    i = 2
    while i <= numb / 2:
        if numb % i == 0:
            return False
        i += 1
    return True


def prime(numb):
    i = 2
    while i <= numb:
        if isprime(i) is True:
            yield i
        i += 1


prime = prime(11)
print("Prime numbers (first 5): ", end="")
for num in prime:
    print(f"{num}", end=" ")
