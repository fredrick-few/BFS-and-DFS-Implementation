# BFS and DFS Graph Traversal

A Python implementation of **Breadth-First Search (BFS)** and **Depth-First Search (DFS)** (both iterative and recursive) using an adjacency list representation. Developed as part of the coursework for **CCS 2214: Data Structures and Algorithms**.

## 1. Overview

Graph traversal algorithms are used to visit and explore vertices (nodes) in a graph.

This project implements two fundamental graph traversal algorithms:

- **BFS (Breadth-First Search):** Uses a **Queue (FIFO)** through Python's `collections.deque` to explore the graph level by level.
- **DFS (Depth-First Search):** Uses a **Stack (LIFO)** for iterative traversal or the **Call Stack** for recursive traversal to explore as deeply as possible along each branch before backtracking.

Both algorithms maintain a `visited` set to prevent revisiting vertices and avoid infinite loops in cyclic graphs.

## 2. Pseudocode

### A. Breadth-First Search (BFS)

```text
ALGORITHM BFS(Graph, Start)

1. Create an empty Queue.
2. Create an empty Visited set.
3. Create an empty Traversal_Order list.

4. Add Start to Visited.
5. Enqueue Start into Queue.

6. WHILE Queue is not empty DO
      a. Dequeue the front vertex from Queue.
      b. Add the vertex to Traversal_Order.

      c. FOR each Neighbour of the vertex DO
            IF Neighbour is not in Visited THEN
                i. Add Neighbour to Visited.
                ii. Enqueue Neighbour into Queue.
            END IF
         END FOR
   END WHILE

7. RETURN Traversal_Order.

END ALGORITHM
```

### B. Depth-First Search (DFS)

**i. Iterative DFS**

```text
ALGORITHM DFS_ITERATIVE(Graph, Start)

1. Create an empty Stack.
2. Create an empty Visited set.
3. Create an empty Traversal_Order list.

4. Add Start to Visited.
5. Push Start onto Stack.

6. WHILE Stack is not empty DO
      a. Pop the top vertex from Stack.
      b. Add the vertex to Traversal_Order.

      c. FOR each Neighbour of the vertex in reverse order DO
            IF Neighbour is not in Visited THEN
                i. Add Neighbour to Visited.
                ii. Push Neighbour onto Stack.
            END IF
         END FOR
   END WHILE

7. RETURN Traversal_Order.

END ALGORITHM
```

**ii. Recursive DFS**

```text
ALGORITHM DFS_RECURSIVE(Graph, Vertex, Visited, Traversal_Order)

1. Add Vertex to Visited.
2. Add Vertex to Traversal_Order.

3. FOR each Neighbour of Vertex DO
      IF Neighbour is not in Visited THEN
          Call DFS_RECURSIVE(Graph, Neighbour, Visited, Traversal_Order).
      END IF
   END FOR

4. RETURN Traversal_Order.

END ALGORITHM
```

## 3. Algorithms

### A. Breadth-First Search (BFS)

**Algorithm:**

1. Initialize an empty queue and a visited set.
2. Mark the starting vertex as visited and add it to the queue.
3. While the queue is not empty:
   - Remove the front vertex from the queue.
   - Add it to the traversal order.
   - Visit each unvisited neighbour, mark it as visited, and add it to the queue.
4. Return the traversal order.

### B. Depth-First Search (DFS)

**Iterative Algorithm:**

1. Initialize a stack and a visited set.
2. Mark the starting vertex as visited and push it onto the stack.
3. While the stack is not empty:
   - Pop the top vertex from the stack.
   - Add it to the traversal order.
   - Push its unvisited neighbours onto the stack after marking them as visited.
4. Return the traversal order.

**Recursive Algorithm:**

1. Mark the current vertex as visited.
2. Add it to the traversal order.
3. For each unvisited neighbour, recursively call DFS.
4. Return the traversal order after all reachable vertices have been explored.

## 4. Sample Graph

The program uses an undirected graph represented using an adjacency list.

```text
       A
      / \
     B   C
    / \   \
   D   E   F
```

The traversal starts from vertex `A`.

## 5. Project Features

- Implementation of BFS using a queue.
- Implementation of iterative DFS using a stack.
- Implementation of recursive DFS using recursion.
- Graph representation using an adjacency list.
- Tracking of visited vertices to prevent repeated visits.
- Returns traversal results as lists for easy comparison.

## 6. Complexity Analysis

| Algorithm | Data Structure | Time Complexity | Space Complexity |
|---|---|---|---|
| BFS | Queue (`deque`) | O(V + E) | O(V) |
| DFS (Iterative) | Stack (`list`) | O(V + E) | O(V) |
| DFS (Recursive) | Call Stack | O(V + E) | O(V) |

Where:
- **V** represents the number of vertices (nodes).
- **E** represents the number of edges.

## 7. Getting Started

### Prerequisites

- Python 3.x

### Clone the Repository

```bash
git clone https://github.com/fredrick-few/BFS-and-DFS-Implementation.git
cd BFS-and-DFS-Implementation
```

### Run the Program

```bash
python bfs_dfs.py
```

## 8. Expected Output

```text
Starting traversal from node 'A':
BFS Traversal:             A -> B -> C -> D -> E -> F
DFS Traversal (Iterative): A -> B -> D -> E -> C -> F
DFS Traversal (Recursive): A -> B -> D -> E -> C -> F
```

## 9. Conclusion

This project demonstrates the implementation and comparison of BFS and DFS graph traversal algorithms in Python. It highlights the differences between queue-based and stack-based traversal approaches, including the use of recursion in DFS.

Both algorithms successfully traverse the sample graph while ensuring that each reachable vertex is visited only once.
