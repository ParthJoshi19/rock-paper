import random

def player(prev_play, opponent_history=[]):
    # Reset history if new match
    if prev_play == "":
        opponent_history.clear()

    opponent_history.append(prev_play)

    # First move
    if len(opponent_history) < 4:
        return random.choice(["R", "P", "S"])

    # Dictionary to store sequences
    plays = ["R", "P", "S"]

    # Look at last 3 moves
    last_sequence = "".join(opponent_history[-3:])

    sequence_counts = {}

    # Count occurrences of sequences
    for i in range(len(opponent_history) - 3):
        seq = "".join(opponent_history[i:i+3])
        next_move = opponent_history[i+3]

        if seq == last_sequence:
            if next_move not in sequence_counts:
                sequence_counts[next_move] = 0
            sequence_counts[next_move] += 1

    # Predict opponent's next move
    if sequence_counts:
        predicted = max(sequence_counts, key=sequence_counts.get)
    else:
        predicted = random.choice(plays)

    # Counter move
    counter = {"R": "P", "P": "S", "S": "R"}

    return counter[predicted]
