import random
import math

N = 8

def heuristic(state):
    conflicts = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def display(state):
    for row in range(N):
        for col in range(N):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

def simulated_annealing():
    state = [random.randint(0, N - 1) for _ in range(N)]
    temperature = 100.0
    cooling_rate = 0.99

    print("Initial State:", state)
    print("Initial Conflicts:", heuristic(state))

    while temperature > 0.01:
        current_cost = heuristic(state)

        if current_cost == 0:
            break

        col = random.randint(0, N - 1)
        new_row = random.randint(0, N - 1)

        neighbor = state.copy()
        neighbor[col] = new_row

        new_cost = heuristic(neighbor)
        delta = new_cost - current_cost

        if delta < 0 or random.random() < math.exp(-delta / temperature):
            state = neighbor

        temperature *= cooling_rate

    print("\nFinal State:", state)
    print("Final Conflicts:", heuristic(state))

    if heuristic(state) == 0:
        print("\nSolution Found!")
        display(state)
    else:
        print("\nNo solution found in this run.")

simulated_annealing()
