"""
WATER JUG PROBLEM - Complete VS Code Ready Implementation
Save as: water_jug.py
Run: python water_jug.py
"""

from collections import deque
from typing import List, Tuple, Optional, Set
import time
import math

class WaterJugProblem:
    """
    ===============================================
    WATER JUG PROBLEM - AI STATE SPACE SEARCH
    ===============================================
    
    State Representation:
        State: (jug1_amount, jug2_amount)
        Example: (3, 0) means Jug1 has 3L, Jug2 empty
    
    Goal State:
        Any state where jug1 or jug2 equals target
        Example: For target=4, (4,0), (4,5), (0,4) are goals
    
    Search Strategy:
        BFS - Guarantees shortest solution path
    """
    
    def __init__(self, jug1_capacity: int, jug2_capacity: int, target: int):
        """Initialize with jug capacities and target amount."""
        self.jug1_capacity = jug1_capacity
        self.jug2_capacity = jug2_capacity
        self.target = target
        self.initial_state = (0, 0)  # Both jugs empty initially
        self.states_explored = 0
        
    def is_goal_state(self, state: Tuple[int, int]) -> bool:
        """Check if we've reached the target."""
        return state[0] == self.target or state[1] == self.target
    
    def get_possible_moves(self, state: Tuple[int, int]) -> List[Tuple[Tuple[int, int], str]]:
        """
        Generate all possible next states from current state.
        
        6 Possible Operations:
        1. Fill Jug 1 completely
        2. Fill Jug 2 completely  
        3. Empty Jug 1
        4. Empty Jug 2
        5. Pour Jug 1 into Jug 2
        6. Pour Jug 2 into Jug 1
        """
        jug1, jug2 = state
        moves = []
        
        # 1. Fill Jug 1
        if jug1 < self.jug1_capacity:
            moves.append(((self.jug1_capacity, jug2), "Fill Jug 1 completely"))
        
        # 2. Fill Jug 2
        if jug2 < self.jug2_capacity:
            moves.append(((jug1, self.jug2_capacity), "Fill Jug 2 completely"))
        
        # 3. Empty Jug 1
        if jug1 > 0:
            moves.append(((0, jug2), "Empty Jug 1"))
        
        # 4. Empty Jug 2
        if jug2 > 0:
            moves.append(((jug1, 0), "Empty Jug 2"))
        
        # 5. Pour Jug 1 -> Jug 2
        if jug1 > 0 and jug2 < self.jug2_capacity:
            amount = min(jug1, self.jug2_capacity - jug2)
            moves.append(((jug1 - amount, jug2 + amount), 
                         f"Pour {amount}L from Jug 1 to Jug 2"))
        
        # 6. Pour Jug 2 -> Jug 1
        if jug2 > 0 and jug1 < self.jug1_capacity:
            amount = min(jug2, self.jug1_capacity - jug1)
            moves.append(((jug1 + amount, jug2 - amount), 
                         f"Pour {amount}L from Jug 2 to Jug 1"))
        
        return moves
    
    def solve_bfs(self) -> Optional[List[Tuple[Tuple[int, int], str]]]:
        """
        Breadth-First Search Implementation
        
        Why BFS?
        - Guarantees shortest path (minimum steps)
        - Complete search (finds solution if exists)
        - Prevents cycles with visited set
        """
        # Queue stores (state, path_taken)
        queue = deque([(self.initial_state, [])])
        visited = {self.initial_state}
        self.states_explored = 0
        
        print(f"Initial State: Jug1={self.jug1_capacity}L (empty), Jug2={self.jug2_capacity}L (empty)")
        print(f"Target: {self.target} liters")
        print("-"*60)
        
        while queue:
            current_state, path = queue.popleft()
            self.states_explored += 1
            
            # Check goal
            if self.is_goal_state(current_state):
                print(f"\n SOLUTION FOUND!")
                print(f"States explored: {self.states_explored}")
                print(f"Steps required: {len(path)}")
                return path
            
            # Explore all possible moves
            for next_state, action in self.get_possible_moves(current_state):
                if next_state not in visited:
                    visited.add(next_state)
                    new_path = path + [(current_state, action)]
                    queue.append((next_state, new_path))
        
        print("\n NO SOLUTION EXISTS")
        print(f"States explored: {self.states_explored}")
        return None
    
    def print_solution(self, solution):
        """Display solution in formatted table."""
        if not solution:
            return
        
        print("\n" + "="*70)
        print("SOLUTION PATH")
        print("="*70)
        print(f"{'Step':<6} {'Jug 1':<12} {'Jug 2':<12} {'Action'}")
        print("-"*70)
        print(f"{'0':<6} {0:<12} {0:<12} {'Start'}")
        
        for i, (state, action) in enumerate(solution, 1):
            # Find next state from action
            for (next_j1, next_j2), act in self.get_possible_moves(state):
                if act == action:
                    print(f"{i:<6} {next_j1:<12} {next_j2:<12} {action}")
                    break
    
    def visualize_solution(self, solution):
        """Create visual representation of the solution."""
        if not solution:
            return
        
        print("\n" + "="*70)
        print("VISUAL REPRESENTATION")
        print("="*70)
        
        # Track all states in solution
        solution_states = [(0, 0)]
        for state, action in solution:
            for (next_j1, next_j2), act in self.get_possible_moves(state):
                if act == action:
                    solution_states.append((next_j1, next_j2))
                    break
        
        for step, (j1, j2) in enumerate(solution_states):
            print(f"\nStep {step}: ({j1}L, {j2}L)")
            # Draw jugs
            self._draw_jugs(j1, j2)
    
    def _draw_jugs(self, level1, level2):
        """ASCII art representation of jugs."""
        max_height = max(self.jug1_capacity, self.jug2_capacity)
        
        for h in range(max_height, -1, -1):
            # Jug 1
            if h == 0:
                print("└───┘", end="     ")
            elif h == max_height:
                print("┌───┐", end="     ")
            elif h <= self.jug1_capacity:
                if h <= level1:
                    print("│▓▓▓│", end="     ")
                else:
                    print("│   │", end="     ")
            else:
                print("     ", end="     ")
            
            # Jug 2
            if h == 0:
                print("└─────┘")
            elif h == max_height:
                print("┌─────┐")
            elif h <= self.jug2_capacity:
                if h <= level2:
                    print("│▓▓▓▓▓│")
                else:
                    print("│     │")
            else:
                print()
        
        print(f" {self.jug1_capacity}L      {self.jug2_capacity}L")


def is_solvable(jug1_cap, jug2_cap, target):
    """Check mathematical solvability using GCD."""
    if target > max(jug1_cap, jug2_cap):
        return False
    return target % math.gcd(jug1_cap, jug2_cap) == 0


def main():
    """Main program with interactive menu."""
    
    print("╔══════════════════════════════════════════════════════════╗")
    print("║          WATER JUG PROBLEM - AI STATE SEARCH            ║")
    print("║                  VS Code Edition                        ║")
    print("╚══════════════════════════════════════════════════════════╝")
    
    while True:
        print("\n" + "="*60)
        print("MAIN MENU")
        print("="*60)
        print("1. Classic Problem (3L & 5L jugs, target 4L) - Die Hard")
        print("2. Medium Problem (4L & 7L jugs, target 2L)")
        print("3. Complex Problem (4L & 9L jugs, target 6L)")
        print("4. Custom Problem")
        print("5. Impossible Problem Demo (2L & 4L, target 3L)")
        print("6. Exit")
        print("-"*60)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '6':
            print("\nGoodbye!")
            break
        
        # Define problems
        if choice == '1':
            jug1, jug2, target = 3, 5, 4
            name = "Classic Die Hard Problem"
        elif choice == '2':
            jug1, jug2, target = 4, 7, 2
            name = "Medium Problem"
        elif choice == '3':
            jug1, jug2, target = 4, 9, 6
            name = "Complex Problem"
        elif choice == '4':
            print("\n--- Custom Problem ---")
            try:
                jug1 = int(input("Enter Jug 1 capacity: "))
                jug2 = int(input("Enter Jug 2 capacity: "))
                target = int(input("Enter target amount: "))
            except ValueError:
                print("Invalid input! Please enter numbers.")
                continue
            name = "Custom Problem"
        elif choice == '5':
            jug1, jug2, target = 2, 4, 3
            name = "Impossible Problem"
        else:
            print("Invalid choice! Please try again.")
            continue
        
        print(f"\n{'='*60}")
        print(f"PROBLEM: {name}")
        print(f"{'='*60}")
        print(f"Jug 1 capacity: {jug1} liters")
        print(f"Jug 2 capacity: {jug2} liters")
        print(f"Target amount: {target} liters")
        
        # Check solvability
        print(f"\nMathematical Analysis:")
        print(f"GCD({jug1}, {jug2}) = {math.gcd(jug1, jug2)}")
        if is_solvable(jug1, jug2, target):
            print(" Problem IS solvable")
        else:
            print(" Problem is NOT solvable")
        
        # Solve using BFS
        problem = WaterJugProblem(jug1, jug2, target)
        solution = problem.solve_bfs()
        
        if solution:
            problem.print_solution(solution)
            problem.visualize_solution(solution)
        else:
            print("\n No solution exists for this problem.")
        
        # Ask to continue
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()