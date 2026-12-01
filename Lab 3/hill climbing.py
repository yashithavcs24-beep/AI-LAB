def cost(board):
    c = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if abs(board[i] - board[j]) == abs(i - j):
                c += 1
    return c


def hill_climbing(board):
    visited = set()

    while True:
        current_cost = cost(board)
        visited.add(tuple(board))

        print("\nCurrent state:", board)
        print("Current cost:", current_cost)

        if current_cost == 0:
            print("Goal state reached!")
            return

        best = None
        min_cost = float("inf")

        print("\nNeighbor states:")

        for i in range(4):
            for j in range(i + 1, 4):
                neighbor = board[:]
                neighbor[i], neighbor[j] = neighbor[j], neighbor[i]

                c = cost(neighbor)
                print("Swap", (i, j), ":", neighbor, "Cost =", c)

                if tuple(neighbor) not in visited and c < min_cost:
                    min_cost = c
                    best = neighbor[:]

        if best is None:
            print("No unvisited neighbors remain.")
            print("Restarting from a new state...")
            board = [1, 3, 0, 2]
            continue

        print("\nBest neighbor:", best)
        print("Minimum cost:", min_cost)

        board = best


hill_climbing([3, 1, 2, 0])
