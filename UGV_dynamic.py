import heapq
import random

SIZE = 20

# Manhattan distance
def h_cost(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def find_path(grid, source, target):
    open_set = []
    heapq.heappush(open_set, (0, source))

    came_from = {}
    cost_so_far = {source: 0}
    explored = set()

    while open_set:
        _, node = heapq.heappop(open_set)

        if node in explored:
            continue
        explored.add(node)

        if node == target:
            break

        x, y = node

        for move in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + move[0], y + move[1]

            if 0 <= nx < SIZE and 0 <= ny < SIZE:
                if grid[nx][ny] == 0:

                    new_cost = cost_so_far[node] + 1

                    if (nx, ny) not in cost_so_far or new_cost < cost_so_far[(nx, ny)]:
                        cost_so_far[(nx, ny)] = new_cost
                        priority = new_cost + h_cost((nx, ny), target)
                        heapq.heappush(open_set, (priority, (nx, ny)))
                        came_from[(nx, ny)] = node

    # reconstruct path
    route = []
    curr = target

    if curr not in came_from:
        return []

    while curr in came_from:
        route.append(curr)
        curr = came_from[curr]

    route.append(source)
    route.reverse()
    return route


def create_environment(prob):
    env = [[0]*SIZE for _ in range(SIZE)]

    for i in range(SIZE):
        for j in range(SIZE):
            if random.random() < prob:
                env[i][j] = 1

    env[0][0] = 0
    env[SIZE-1][SIZE-1] = 0

    return env


def ugv_navigation(env, start, goal):
    pos = start
    path_taken = [pos]

    replan_count = 0
    move_count = 0

    while pos != goal:
        route = find_path(env, pos, goal)

        if len(route) <= 1:
            print("Path blocked completely")
            return path_taken, replan_count, move_count

        next_pos = route[1]

        # simulate dynamic obstacle
        if random.random() < 0.3:
            env[next_pos[0]][next_pos[1]] = 1
            replan_count += 1
            continue

        pos = next_pos
        path_taken.append(pos)
        move_count += 1

    return path_taken, replan_count, move_count


# MAIN EXECUTION
environment = create_environment(0.2)

start_node = (0, 0)
goal_node = (SIZE-1, SIZE-1)

final_path, replans, steps = ugv_navigation(environment, start_node, goal_node)

print("\nComputed Path:", final_path)

print("\nPerformance Metrics:")
print("Total Path Length:", len(final_path))
print("Steps Executed:", steps)
print("Replanning Count:", replans)
