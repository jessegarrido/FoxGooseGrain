"""
Fox, Goose, and Grain River Crossing Puzzle Solver

The farmer needs to transport a fox, a goose, and a bag of grain across a river.
Constraints:
- The boat can only hold the farmer and one other item
- The fox cannot be left alone with the goose (fox eats goose)
- The goose cannot be left alone with the grain (goose eats grain)
"""

from collections import deque
from typing import List, Tuple, Set


class State:
    """Represents the state of the puzzle at any point in time."""
    
    def __init__(self, left: Set[str], right: Set[str], farmer_location: str):
        """
        Initialize a state.
        
        Args:
            left: Set of items on the left bank
            right: Set of items on the right bank
            farmer_location: 'left' or 'right' indicating where the farmer is
        """
        self.left = frozenset(left)
        self.right = frozenset(right)
        self.farmer_location = farmer_location
    
    def is_valid(self) -> bool:
        """Check if the current state is valid (constraints not violated)."""
        # Check left bank: fox and goose cannot be together without farmer
        # And goose and grain cannot be together without farmer
        if self.farmer_location != 'left':
            if 'fox' in self.left and 'goose' in self.left:
                return False
            if 'goose' in self.left and 'grain' in self.left:
                return False
        
        # Check right bank
        if self.farmer_location != 'right':
            if 'fox' in self.right and 'goose' in self.right:
                return False
            if 'goose' in self.right and 'grain' in self.right:
                return False
        
        return True
    
    def is_goal(self) -> bool:
        """Check if all items have been transported to the right bank."""
        return len(self.right) == 3 and self.farmer_location == 'right'
    
    def get_possible_moves(self) -> List['State']:
        """Get all valid states reachable from the current state."""
        possible_states = []
        
        if self.farmer_location == 'left':
            # Farmer can take one item from left or go alone
            current_bank = set(self.left)
            other_bank = set(self.right)
            next_location = 'right'
        else:
            # Farmer can take one item from right or go alone
            current_bank = set(self.right)
            other_bank = set(self.left)
            next_location = 'left'
        
        # Option 1: Farmer goes alone
        if self.farmer_location == 'left':
            new_state = State(current_bank, other_bank, next_location)
        else:
            new_state = State(other_bank, current_bank, next_location)
        
        if new_state.is_valid():
            possible_states.append(new_state)
        
        # Option 2: Farmer takes one item
        for item in current_bank:
            new_current_bank = current_bank - {item}
            new_other_bank = other_bank | {item}
            
            if self.farmer_location == 'left':
                new_state = State(new_current_bank, new_other_bank, next_location)
            else:
                new_state = State(new_other_bank, new_current_bank, next_location)
            
            if new_state.is_valid():
                possible_states.append(new_state)
        
        return possible_states
    
    def __eq__(self, other):
        """Check if two states are equal."""
        if not isinstance(other, State):
            return False
        return (self.left == other.left and 
                self.right == other.right and 
                self.farmer_location == other.farmer_location)
    
    def __hash__(self):
        """Make state hashable for use in sets."""
        return hash((self.left, self.right, self.farmer_location))
    
    def __repr__(self):
        """String representation of the state."""
        left_str = ', '.join(sorted(self.left)) if self.left else 'empty'
        right_str = ', '.join(sorted(self.right)) if self.right else 'empty'
        farmer_symbol = '🚤' if self.farmer_location == 'left' else '🚤'
        left_farmer = ' (🚤)' if self.farmer_location == 'left' else ''
        right_farmer = ' (🚤)' if self.farmer_location == 'right' else ''
        return f"LEFT: [{left_str}]{left_farmer} | RIGHT: [{right_str}]{right_farmer}"


def solve_puzzle() -> List[State]:
    """
    Solve the Fox, Goose, and Grain puzzle using BFS.
    
    Returns:
        List of states representing the solution path, or empty list if no solution
    """
    # Initial state: all items and farmer on left bank
    initial_state = State({'fox', 'goose', 'grain'}, set(), 'left')
    
    if not initial_state.is_valid():
        return []
    
    # BFS to find solution
    queue = deque([(initial_state, [])])
    visited = {initial_state}
    
    while queue:
        current_state, path = queue.popleft()
        
        if current_state.is_goal():
            return path + [current_state]
        
        for next_state in current_state.get_possible_moves():
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [current_state]))
    
    return []


def main():
    """Main function to run the puzzle solver."""
    print("=" * 70)
    print("FOX, GOOSE, AND GRAIN RIVER CROSSING PUZZLE")
    print("=" * 70)
    print()
    
    solution = solve_puzzle()
    
    if solution:
        print(f"✓ Solution found in {len(solution) - 1} moves!")
        print()
        
        for i, state in enumerate(solution):
            print(f"Step {i}:")
            print(f"  {state}")
            print()
        
        print("=" * 70)
        print("MOVE SEQUENCE:")
        print("=" * 70)
        
        for i in range(len(solution) - 1):
            current = solution[i]
            next_state = solution[i + 1]
            
            # Determine what was moved
            items_moved = []
            
            if current.farmer_location == 'left':
                item_difference = current.left - next_state.left
                if item_difference:
                    items_moved = list(item_difference)
            else:
                item_difference = current.right - next_state.right
                if item_difference:
                    items_moved = list(item_difference)
            
            from_bank = current.farmer_location
            to_bank = next_state.farmer_location
            
            if items_moved:
                item_str = ' and '.join(items_moved)
                print(f"Move {i + 1}: Farmer takes {item_str} from {from_bank} to {to_bank}")
            else:
                print(f"Move {i + 1}: Farmer goes alone from {from_bank} to {to_bank}")
    else:
        print("✗ No solution found!")


if __name__ == '__main__':
    main()
