

# time and space  O(rows*cols)

# follow up
# find contour points

def is_contour_point(image, x, y):
    rows = len(image)
    cols = len(image[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for dx, dy in directions:
        new_x, new_y = x + dx, y + dy

        # touches the boundary of image
        if not (0 <= new_x < rows and 0 <= new_y < cols):
            return True

        # neighbor has different value
        if image[new_x][new_y] != image[x][y]:
            return True

    return False







# dfs
def find_connected_visited_set_dfs(image, start):
    start_x, start_y = start
    visited = set()
    res = []

    def dfs(image, x, y, start_x, start_y, res, visited):
        start_val = image[start_x][start_y]
        if x < 0 or y < 0 or x >= len(image) or y >= len(image[0]) or (x, y) in visited or image[x][y] != start_val:
            return
        res.append((x, y))
        visited.add((x, y))

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            new_x, new_y = x + dx, y + dy
            dfs(image, new_x, new_y, start_x, start_y, res, visited)

    dfs(image, start_x, start_y, start_x, start_y, res, visited)
    return res




import collections
# bfs
def find_connected_visited_set_bfs(image, start):
    rows = len(image)
    cols = len(image[0])
    start_val = image[start[0]][start[1]]
    queue = collections.deque([start])
    visited = {start}
    res = []
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    while queue:
        x, y = queue.popleft()
        res.append((x, y))
        for dx, dy in directions:
            new_x, new_y = dx + x, dy + y
            if 0 <= new_x < rows and 0 <= new_y < cols and (new_x, new_y) not in visited and image[new_x][new_y] == start_val:
                queue.append((new_x, new_y))
                visited.add((new_x, new_y))
    return res


def find_connected_modify_img(image, start):
    rows = len(image)
    cols = len(image[0])
    res = []
    start_val = image[start[0]][start[1]]
    queue = collections.deque([start])
    image[start[0]][start[1]] = 1 if image[start[0]][start[1]] == 0 else 0
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    while queue:
        x, y = queue.popleft()
        res.append((x, y))
        for dx, dy in directions:
            new_x, new_y = dx + x, dy + y
            if 0 <= new_x < rows and 0 <= new_y < cols and image[new_x][new_y] == start_val:
                image[new_x][new_y] = 1 if image[new_x][new_y] == 0 else 0
                queue.append((new_x, new_y))
    return res



image = [[1, 0, 0, 1],
         [0, 0, 1, 1],
         [0, 0, 0, 1]]

start = (1, 1)
result = find_connected_visited_set_bfs(image, start)
print(sorted(result))

result = find_connected_visited_set_dfs(image, start)
print(sorted(result))


# result = find_connected_modify_img(image, start)
# print(sorted(result))



# example 2
image = [[1, 0, 0, 0, 0, 1],
         [0, 0, 1, 0, 0, 1],
         [0, 0, 0, 0, 0, 1],
         [1, 0, 0, 0, 0, 1],
         [1, 1, 0, 0, 1, 1],]
start = (1, 1)
result = find_connected_visited_set_bfs(image, start)
print(sorted(result))

# result = find_connected_modify_img(image, start)
# print(sorted(result))