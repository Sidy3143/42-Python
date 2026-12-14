import sys

args = sys.argv[1:]
valid_scores = []
for arg in args:
    try:
        score = int(arg)
        valid_scores.append(int(arg))
    except ValueError as e:
        print(f"Invalid parameter: '{value}'")
if not valid_scores:
    print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
else:
    print(f"Scores processed: {valid_scores}")
    print(f"Total players: {len(args)}")
    print(f"Total score: {sum(valid_scores)}")
    print(f"Average score: {sum(valid_scores) / len(args)}")
    print(f"High score: {max(valid_scores)}")
    print(f"Low score: {min(valid_scores)}")
    print(f"Score range: {max(valid_scores) - min(valid_scores)}")
