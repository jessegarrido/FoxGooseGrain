"""Solve the classic fox, goose, and grain river crossing puzzle.

State is represented as a tuple of four booleans:
    (farmer, fox, goose, grain)
False = left bank, True = right bank.

The boat can carry the farmer alone or the farmer plus one item.
The fox and goose cannot be left alone together without the farmer.
The goose and grain cannot be left alone together without the farmer.
"""
from collections import deque

ITEMS = ["farmer", "fox", "goose", "grain"]


def is_valid(state):
    farmer, fox, goose, grain = state
    # If farmer is not with fox and goose are together, invalid.
    if fox == goose != farmer:
        return False
    # If farmer is not with goose and grain are together, invalid.
    if goose == grain != farmer:
        return False
    return True


def move(state, passenger_index):
    farmer = state[0]
    new_state = list(state)
    # Farmer always moves.
    new_state[0] = not farmer
    # Optionally move one passenger with the farmer.
    if passenger_index is not None:
        new_state[passenger_index] = not new_state[passenger_index]
    return tuple(new_state)


def neighbors(state):
    # Farmer alone.
    yield move(state, None)
    # Farmer with one item.
    for item_index in range(1, len(ITEMS)):
        if state[item_index] == state[0]:
            yield move(state, item_index)


def state_description(state):
    left = [ITEMS[i] for i, side in enumerate(state) if not side]
    right = [ITEMS[i] for i, side in enumerate(state) if side]
    return f"Left: {', '.join(left) or 'none'} | Right: {', '.join(right) or 'none'}"


def find_solution():
    start = (False, False, False, False)
    goal = (True, True, True, True)
    queue = deque([start])
    came_from = {start: None}
    move_taken = {start: None}

    while queue:
        current = queue.popleft()
        if current == goal:
            path = []
            node = current
            while node is not None:
                path.append((node, move_taken[node]))
                node = came_from[node]
            path.reverse()
            return path

        for next_state in neighbors(current):
            if next_state in came_from:
                continue
            if not is_valid(next_state):
                continue
            came_from[next_state] = current
            move_taken[next_state] = next_state
            queue.append(next_state)
    return None


def format_move(from_state, to_state):
    passenger = "farmer"
    for i in range(1, len(ITEMS)):
        if from_state[i] != to_state[i]:
            passenger = f"farmer + {ITEMS[i]}"
            break
    direction = "right" if to_state[0] else "left"
    return f"Cross to {direction} bank with {passenger}."


def main():
    solution = find_solution()
    if not solution:
        print("No solution found.")
        return

    print("Fox, Goose, and Grain puzzle solution:\n")
    for idx in range(1, len(solution)):
        from_state, _ = solution[idx - 1]
        to_state, _ = solution[idx]
        print(f"Step {idx}: {format_move(from_state, to_state)}")
        print(f"    {state_description(to_state)}\n")


if __name__ == "__main__":
    main()
