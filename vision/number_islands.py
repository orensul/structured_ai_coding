

import collections

# bfs O(m*n) time and space where m is the number of rows and n is the number of columns of the grid
def num_islands_bfs(grid):
    num_islands = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "1":
                queue = collections.deque([(i, j)])
                num_islands += 1
                while queue:
                    x, y = queue.popleft()
                    if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]) or grid[x][y] == "0":
                        continue
                    grid[x][y] = "0"
                    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
                    for dx, dy in directions:
                        new_x, new_y = dx + x, dy + y
                        queue.append((new_x, new_y))
    return num_islands

# iterative dfs O(m*n) time and space where m is the number of rows and n is the number of columns of the grid
def num_islands_iter_dfs(grid):
    num_islands = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "1":
                num_islands += 1
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]) or grid[x][y] == "0":
                        continue
                    grid[x][y] = "0"
                    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
                    for dx, dy in directions:
                        new_x, new_y = dx + x, dy + y
                        stack.append((new_x, new_y))
    return num_islands

# recursive DFS: O(m*n) time and space where m is the number of rows and n is the number of columns of the grid
def num_islands_rec_dfs(grid):
    def dfs(i, j):
        if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] == "0":
            return
        grid[i][j] = "0"
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for di, dj in directions:
            new_i, new_j = di+ i, dj + j
            dfs(new_i, new_j)

    num_islands = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == "1":
                num_islands += 1
                dfs(i, j)
    return num_islands


grid = [["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]]


print(num_islands_bfs(grid))

grid = [["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]]

print(num_islands_iter_dfs(grid))

grid = [["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]]


print(num_islands_rec_dfs(grid))

grid = [["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]]

print(num_islands_bfs(grid))

grid = [["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]]


print(num_islands_iter_dfs(grid))


grid = [["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]]

print(num_islands_rec_dfs(grid))
