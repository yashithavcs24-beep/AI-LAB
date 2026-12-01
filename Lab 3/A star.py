import heapq

def misplaced(s, goal):
    return sum(s[i] != 0 and s[i] != goal[i] for i in range(9))

def manhattan(s, goal):
    d = 0
    for n in range(1, 9):
        a, b = s.index(n), goal.index(n)
        d += abs(a//3-b//3) + abs(a%3-b%3)
    return d

def neighbors(s):
    z = s.index(0)
    r, c = z//3, z%3
    ans = []

    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            x = nr*3+nc
            a = list(s)
            a[z], a[x] = a[x], a[z]
            ans.append(tuple(a))

    return ans

def astar(start, goal, h):
    pq = [(h(start,goal), 0, start, [])]
    visited = set()

    while pq:
        f, g, s, path = heapq.heappop(pq)

        if s in visited:
            continue
        visited.add(s)

        path = path + [s]

        if s == goal:
            return path

        for x in neighbors(s):
            if x not in visited:
                ng = g + 1
                heapq.heappush(pq, (ng+h(x,goal), ng, x, path))

    return []


def show(path, goal, h):
    for i, s in enumerate(path):
        print("\nMove:", i)
        print(s[0:3])
        print(s[3:6])
        print(s[6:9])

        g = i
        hv = h(s, goal)
        print("g =", g, "h =", hv, "f =", g+hv)

    print("Total Moves =", len(path)-1)


start = (2,8,3, 1,6,4, 7,0,5 )
goal  = (1,2,3, 8,0,4, 7,6,5)

print("\n--- MISPLACED TILES ---")
p = astar(start, goal, misplaced)
show(p, goal, misplaced)

print("\n--- MANHATTAN DISTANCE ---")
p = astar(start, goal, manhattan)
show(p, goal, manhattan)
