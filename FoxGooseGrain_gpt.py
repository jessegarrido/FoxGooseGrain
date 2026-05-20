# Fox, Goose, and Grain River Crossing Puzzle Solver
# Author: Copilot (GPT-4.1)
#
# The puzzle:
# - Farmer must transport fox, goose, and grain across a river.
# - Boat holds farmer + one item.
# - Fox cannot be left alone with goose.
# - Goose cannot be left alone with grain.
#
# This program finds a sequence of moves to solve the puzzle.

from collections import deque

# State: (farmer, fox, goose, grain)
# Each can be 'L' (left) or 'R' (right)
# Example: ('L','L','L','L') = all on left bank
# Moves: Farmer crosses alone or with one item

ITEMS = ['farmer', 'fox', 'goose', 'grain']

# Check if a state is safe (no eating)
def is_safe(state):
    f, x, g, r = state
    # If farmer is not with fox and goose are together, fox eats goose
    if f != x and x == g:
        return False
    # If farmer is not with goose and goose and grain are together, goose eats grain
    if f != g and g == r:
        return False
    return True

# Generate all possible next states from current state
def get_next_states(state):
    f, x, g, r = state
    side = f  # Farmer's current side
    next_side = 'R' if side == 'L' else 'L'
    moves = []
    # Farmer crosses alone
    new_state = (next_side, x, g, r)
    if is_safe(new_state):
        moves.append((new_state, 'Farmer crosses alone'))
    # Farmer crosses with fox
    if x == side:
        new_state = (next_side, next_side, g, r)
        if is_safe(new_state):
            moves.append((new_state, 'Farmer takes Fox'))
    # Farmer crosses with goose
    if g == side:
        new_state = (next_side, x, next_side, r)
        if is_safe(new_state):
            moves.append((new_state, 'Farmer takes Goose'))
    # Farmer crosses with grain
    if r == side:
        new_state = (next_side, x, g, next_side)
        if is_safe(new_state):
            moves.append((new_state, 'Farmer takes Grain'))
    return moves

def solve():
    start = ('L', 'L', 'L', 'L')
    goal = ('R', 'R', 'R', 'R')
    queue = deque()
    queue.append((start, []))
    visited = set()
    visited.add(start)
    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        for next_state, move in get_next_states(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [(move, next_state)]))
    return None

def print_solution(solution):
    print('Solution:')
    for i, (move, state) in enumerate(solution, 1):
        print(f"{i}. {move} -> {state}")

if __name__ == "__main__":
    solution = solve()
    if solution:
        print_solution(solution)
    else:
        print("No solution found.")
