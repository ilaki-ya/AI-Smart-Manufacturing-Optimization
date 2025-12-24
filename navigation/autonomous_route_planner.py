from collections import deque

GRID_SIZE = 10
START = (0, 0)
GOAL = (9, 9)

OBSTACLES = {
    (3, 3), (3, 4), (4, 4),
    (6, 6), (6, 7), (7, 7)
}

def get_neighbors(position):
    x, y = position
    moves = [
        (x + 1, y), (x - 1, y),
        (x, y + 1), (x, y - 1)
    ]

    valid = []
    for nx, ny in moves:
        if (
            0 <= nx < GRID_SIZE and
            0 <= ny < GRID_SIZE and
            (nx, ny) not in OBSTACLES
        ):
            valid.append((nx, ny))
    return valid


def bfs_navigation():
    queue = deque()
    queue.append((START, [START]))
    visited = set([START])

    while queue:
        current, path = queue.popleft()

        if current == GOAL:
            return path, True

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return [], False


# Run navigation
path, success = bfs_navigation()

print("📍 Start:", START)
print("🎯 Goal:", GOAL)
print("🧱 Obstacles:", OBSTACLES)
print("🛣️ Path length:", len(path))
print("✅ Success:", success)
print("🧭 Path:", path)
