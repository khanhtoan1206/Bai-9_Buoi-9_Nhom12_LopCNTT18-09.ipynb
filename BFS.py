import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ds cạnh
edges = [
    (0, 1, 0), (1, 2, 0), (1, 3, 2),
    (0, 2, 0), (0, 12, 0), (12, 13, 12),
    (13, 11, 13), (11, 1, 11),
    (5, 10, 5), (10, 8, 10),
    (8, 6, 8), (6, 4, 6), (4, 3, 4),
    (2, 4, 0),
    (6, 7, 0),
    (6, 5, 0),
    (5, 9, 5),
    (13, 9, 13)
]

# Tạo đồ thị
G = nx.Graph()
for u, v, w in edges:
    G.add_edge(u, v, weight=w)
pos = {
    0:  (-2.0, -0.5),
    1:  (-1.5,  1.0),
    2:  (-0.8,  1.6),
    3:  (-0.5,  0.5),
    4:  (0.0,   1.0),
    5:  (1.5,   0.3),
    6:  (0.8,   1.2),
    7:  (1.2,   1.8),
    8:  (1.6,   1.4),
    9:  (2.0,  -0.2),
    10: (2.2,   0.7),
    11: (-1.0,  0.2),
    12: (-1.6, -1.4),
    13: (0.0,  -0.8),
}
def bfs(start):
    visited = []
    queue = deque([start])

    while queue:
        u = queue.popleft()
        if u not in visited:
            visited.append(u)
            print("Đi tới đỉnh:", u)
            for neigh in sorted(G.neighbors(u)): 
                if neigh not in visited:
                    queue.append(neigh)
    return visited


visited = bfs(0)
print("Thứ tự duyệt BFS:", visited)

# đồ thị 
plt.figure(figsize=(8, 6))
nx.draw(G, pos, with_labels=True, node_color="lightgreen",
        node_size=700, font_size=10, edge_color="gray")
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_color="red")

plt.title("Đồ thị - duyệt theo chiều rộng (BFS)")
plt.axis('off')
plt.show()
