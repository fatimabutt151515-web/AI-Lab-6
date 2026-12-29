"""AI Lab 6: Depth-first search using an explicit stack.

The graph and child ordering follow the tree in the lab handout. Children are
listed from left to right; they are pushed in reverse so the stack visits them
in the pictured left-to-right order.
"""

graph = {
    "A": ["B", "F", "D", "E"],
    "B": ["K", "J"],
    "K": ["N", "M"],
    "D": ["G"],
    "E": ["C", "H", "I"],
    "I": ["L"],
    "F": [], "J": [], "N": [], "M": [], "G": [],
    "C": [], "H": [], "L": [],
}


def depth_first_search(graph, start, goal):
    """Return (visit_order, path_to_goal), or (visit_order, None)."""
    stack = [(start, [start])]
    visited = set()
    visit_order = []

    while stack:
        node, path = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        visit_order.append(node)

        if node == goal:
            return visit_order, path

        # Reverse push order makes the leftmost child come off the LIFO stack first.
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))

    return visit_order, None


if __name__ == "__main__":
    start_node = "A"
    goal_node = "G"
    order, path = depth_first_search(graph, start_node, goal_node)

    print("DFS visit order:", " -> ".join(order))
    if path:
        print("Goal path:", " -> ".join(path))
    else:
        print(f"Goal {goal_node} was not found.")
