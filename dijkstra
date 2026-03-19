import heapq
import random

ROWS, COLS = 70, 70

# generate grid with obstacle density
def generate_grid(density=0.2):
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    for i in range(ROWS):
        for j in range(COLS):
            if random.random() < density:
                grid[i][j] = 1  # obstacle

    return grid


def get_neighbors(x, y):
    moves = [(0,1),(1,0),(-1,0),(0,-1)]
    return [(x+dx, y+dy) for dx,dy in moves]


def dijkstra_grid(grid, start, goal):
    pq = [(0, start)]
    visited = set()
    parent = {}

    dist = {start: 0}

    while pq:
        cost, (x,y) = heapq.heappop(pq)

        if (x,y) in visited:
            continue
        visited.add((x,y))

        if (x,y) == goal:
            break

        for nx, ny in get_neighbors(x,y):
            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if grid[nx][ny] == 1:
                    continue

                new_cost = cost + 1

                if (nx,ny) not in dist or new_cost < dist[(nx,ny)]:
                    dist[(nx,ny)] = new_cost
                    parent[(nx,ny)] = (x,y)
                    heapq.heappush(pq, (new_cost, (nx,ny)))

    # reconstruct path
    path = []
    curr = goal
    while curr != start:
        path.append(curr)
        curr = parent.get(curr)
        if curr is None:
            return None
    path.append(start)
    path.reverse()

    return path


# RUN
grid = generate_grid(0.2)  # low density

start = (0,0)
goal = (69,69)

path = dijkstra_grid(grid, start, goal)

print("Path Length:", len(path) if path else "No Path")
