from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}


def dfs(graph, node, visited=None):
    
    if visited is None:
        visited = set()
        
    visited.add(node)
    print(f"{node} is now visited")
    for neigbour in graph[node]:
        if neigbour not in visited:
            dfs(graph, neigbour, visited)
    
    return visited


def bfs(graph, start):
    visited = set()
    queue = deque([start])
    print(f"visited={visited}, queue={queue}")
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(f"node={node}")

            visited.add(node)
            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)
                
    
  
dfs(graph, 'A')
print("\n\nBFS")
bfs(graph, 'A')