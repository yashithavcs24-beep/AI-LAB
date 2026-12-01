def print_board(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def dfs(state, goal, visited, path):

    if state == goal:
        print("DFS Solution")
        print("Moves:", len(path) - 1)

        for s in path:
            print_board(s)

        return True

    visited.add(state)

    blank = state.index(0)
    row = blank // 3
    col = blank % 3

    # UP, DOWN, LEFT, RIGHT
    moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in moves:

        nr = row + dr
        nc = col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:

            new_blank = nr * 3 + nc

            new_state = list(state)

            new_state[blank], new_state[new_blank] = \
                new_state[new_blank], new_state[blank]

            new_state = tuple(new_state)

            if new_state not in visited:

                if dfs(new_state, goal, visited,
                       path + [new_state]):
                    return True

    return False


def dls(state, goal, limit, path, visited):

    if state == goal:
        print("IDS Solution")
        print("Moves:", len(path) - 1)

        for s in path:
            print_board(s)

        return True

    if limit == 0:
        return False

    visited.add(state)

    blank = state.index(0)
    row = blank // 3
    col = blank % 3

    # UP, DOWN, LEFT, RIGHT
    moves = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    for dr, dc in moves:

        nr = row + dr
        nc = col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:

            new_blank = nr * 3 + nc

            new_state = list(state)

            new_state[blank], new_state[new_blank] = \
                new_state[new_blank], new_state[blank]

            new_state = tuple(new_state)

            if new_state not in visited:

                if dls(new_state, goal, limit - 1,
                       path + [new_state], visited):
                    return True

    return False


def ids(initial, goal):

    limit = 0

    while True:

        visited = set()

        if dls(initial, goal, limit,
               [initial], visited):
            return True

        limit += 1



initial = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)

goal = (
    1, 2, 3,
    4, 5, 6,
    7, 8, 0
)


print("INITIAL STATE")
print_board(initial)

print("GOAL STATE")
print_board(goal)


# Run DFS
visited = set()
dfs(initial, goal, visited, [initial])

print("--------------------")

ids(initial, goal)
