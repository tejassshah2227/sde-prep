def find_path_sum(maze):
    n = len(maze)
    # Ensure maze is non-empty and square
    if n == 0 or len(maze[0]) != n:
        return None

    # visited matrix to track visited cells
    visited = [[False] * n for _ in range(n)]
    print(f"visited={visited}\n")
    
    def dfs(i,j, curr_sum):
        
        if i < 0 or j < 0 or j >= n or i >= n or maze[i][j] == 0 or visited[i][j]:
            print(f"\nnot a valid combo: i={i}, j={j}, maze[i][j]={maze[i][j]}")
            return None
        
        curr_sum += maze[i][j]
        print(f"\ni={i}, j={j}, curr_sum={curr_sum}")
        
        if i ==n-1 and j == n-1:
            return curr_sum
        
        visited[i][j] = True
        print(f"after visited: {visited}")
        for di, dj in [(1,0),(0,1),(-1,0),(0,-1)]:
            result = dfs(i + di, j + dj, curr_sum)
            if result is not None:
                return result
        visited[i][j] = False
        return None

    return dfs(0, 0, 0)

# Example usage:
maze = [
    [1, 2, 0, 3],
    [0, 3, 4, 0],
    [5, 0, 2, 1],
    [2, 3, 0, 4]
]

result = find_path_sum(maze)
if result is not None:
    print("Path found with sum:", result)
else:
    print("No path exists.")



    