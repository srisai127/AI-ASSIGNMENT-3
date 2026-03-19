import heapq
import random
import time
import math

ROWS, COLS = 30, 60
FREE, BLOCKED = 0, 1

def heuristic(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def neighbors(r, c):
    dirs = [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
    for dr, dc in dirs:
        nr, nc = r+dr, c+dc
        if 0 <= nr < ROWS and 0 <= nc < COLS:
            yield (nr, nc), (math.sqrt(2) if dr and dc else 1.0)

def astar(grid, start, goal):
    pq = [(heuristic(start, goal), 0, start)]
    g_cost = {start: 0}
    parent = {}

    while pq:
        f, g, node = heapq.heappop(pq)

        if node == goal:
            break

        for nb, w in neighbors(*node):
            if grid[nb[0]][nb[1]] == BLOCKED:
                continue

            new_g = g + w
            if new_g < g_cost.get(nb, float("inf")):
                g_cost[nb] = new_g
                parent[nb] = node
                heapq.heappush(pq, (new_g + heuristic(nb, goal), new_g, nb))

    # reconstruct path
    path = []
    cur = goal
    while cur != start:
        path.append(cur)
        cur = parent.get(cur)
        if cur is None:
            return None
    path.append(start)
    path.reverse()
    return path

# ===== MAIN =====
density = 0.2
grid = [[1 if random.random() < density else 0 for _ in range(COLS)] for _ in range(ROWS)]

start = (2,2)
goal = (25,55)

grid[start[0]][start[1]] = FREE
grid[goal[0]][goal[1]] = FREE

t1 = time.time()
path = astar(grid, start, goal)
t2 = time.time()

if path:
    total_dist = 0
    for i in range(len(path)-1):
        total_dist += math.hypot(path[i+1][0]-path[i][0], path[i+1][1]-path[i][1])

    straight = heuristic(start, goal)
    efficiency = (straight / total_dist) * 100

    print("\nSTATIC UGV RESULT")
    print("Path length:", round(total_dist,2))
    print("Steps:", len(path))
    print("Efficiency:", round(efficiency,2), "%")
    print("Time:", round(t2-t1,4), "sec")
else:
    print("No path found")
