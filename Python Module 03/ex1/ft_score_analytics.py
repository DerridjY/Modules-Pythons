import sys
print("=== Player Score Analytics ===")
if len(sys.argv) == 1:
    print("No scores provided")
    print("Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    sys.exit(0)
tab = []
try:
    for arg in sys.argv[1:]:
        tab.append(int(arg))
    print(f"Scores processed: {tab}")
    print(f"Total players: {len(tab)}")
    print(f"Total score: {sum(tab)}")
    print(f"Average score: {sum(tab) / len(tab)}")
    print(f"High score: {max(tab)}")
    print(f"Low score: {min(tab)}")
    print(f"Score range: {max(tab) - min(tab)}")
except ValueError:
    print("Wrong kind of argument, print a number")
