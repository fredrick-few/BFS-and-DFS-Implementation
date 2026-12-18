
from collections import deque


def bfs(graph: dict, start) -> list:
    """Perform Breadth-First Search starting from start."""
    visited = set([start])
    queue = deque([start])
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


def dfs_iterative(graph: dict, start) -> list:
    """Perform iterative Depth-First Search using a stack."""
    visited = {start}
    stack = [start]
    traversal_order = []

    while stack:
        current = stack.pop()
        traversal_order.append(current)

        # Reverse neighbors to preserve traversal order
        for neighbor in reversed(graph.get(current, [])):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return traversal_order


def dfs_recursive(graph: dict, start, visited=None,
                  traversal_order=None) -> list:
    """Perform recursive Depth-First Search."""
    if visited is None:
        visited = set()
    if traversal_order is None:
        traversal_order = []

    visited.add(start)
    traversal_order.append(start)

    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, traversal_order)

    return traversal_order


if __name__ == "__main__":

    # Sample undirected graph represented as an adjacency list
    #     A
    #    / \
    #   B   C
    #  / \   |
    # D   E  F

    sample_graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B"],
        "F": ["C"]
    }

    start_node = "A"

    print(f"Starting traversal from node '{start_node}':")
    print("BFS Traversal:            ",
          " -> ".join(bfs(sample_graph, start_node)))

    print("DFS Traversal (Iterative):",
          " -> ".join(dfs_iterative(sample_graph, start_node)))

    print("DFS Traversal (Recursive):",
          " -> ".join(dfs_recursive(sample_graph, start_node)))
