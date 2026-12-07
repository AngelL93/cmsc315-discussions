"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Return an empty list if the starting node does not exist.
    if start not in graph:
        return []

    # A queue is used to visit nodes in FIFO order.
    queue = deque([start])

    # Track visited nodes to prevent visiting them again.
    visited = {start}

    # Store the order in which nodes are visited.
    traversal = []

    while queue:

        # Remove the first node to traversal list.
        node = queue.popleft()

        # Add the node to the traversal list.
        traversal.append(node)

        #Check each neighbor connected to the node.
        for neighbor in graph[node]:
            if neighbor not in visited:

                # Mark the neighbor as visited.
                visited.add(neighbor)

                # Add neighbors to the queue to visit them during the next level.
                queue.append(neighbor)

    # BFS visits node level by level, while DFS explores one branch before moving to another
    return traversal


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")

    # Nodes represent locations. Edges represent connections between locations.
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "E", "F"],
        "D": ["B"],
        "E": ["B", "C"],
        "F": ["C"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    # Display each node and its connections.
    for node, neighbors in graph.items():
        print(node, ":", ", ".join(neighbors))

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    # Select A as the starting node.
    start = "A"

    # BFS visits the starting node, followed by its neighbors, and then the next level of nodes.
    result = bfs(graph, start)

    print("Starting node:", start)
    print("Traversal order:", ", ".join(result))

    # Add a new node G connected to B.
    graph["G"] = ["B"]
    graph["B"].append("G")

    # Perform BFS again with the updated graph.
    print("Updated traversal:",
          ", ".join(bfs(graph, start)))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge case 1: Graph with only one node.
    # BFS visits only the starting node.
    print("Edge Case 1")
    single_graph = {"A": []}
    print("Single node:", "," .join(bfs(single_graph, "A")))

    # Edge case 2: Disconnected graph. BFS cannot reach nodes without a connection.
    print()
    print("Edge Case 2")
    disconnected_graph = {
        "A": ["B"],
        "B": ["A"],
        "C": []
    }

    print("Disconnected graph:", "," .join(bfs(disconnected_graph, "A")))

    print("\n=== REAL-WORLD EXAMPLE ===")

    # Nodes represent people on social media.
    # Edges represent friendships between people.
    friends = {
        "Alex": ["John", "Sarah"],
        "John": ["Alex", "Mike"],
        "Sarah": ["Alex", "Emily"],
        "Mike": ["John", "David"],
        "Emily": ["Sarah"],
        "David": ["Mike"]
    }

    # Start the BFS traversal from Alex.
    result = bfs(friends, "Alex")

    # Display the order of social connections.
    print("Friend search order:")
    print(" -> ".join(result))

if __name__ == "__main__":
    main()