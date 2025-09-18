def tinh_bac(graph):
    """Tính bậc của từng đỉnh trong đồ thị"""
    return {node: len(neighbors) for node, neighbors in graph.items()}

def kiem_tra_lien_thong(graph):
    """Kiểm tra xem đồ thị có liên thông không (bỏ qua các đỉnh cô lập)"""
    # Lấy một đỉnh bất kỳ có cạnh
    start_node = None
    for node, neighbors in graph.items():
        if neighbors:   # chọn đỉnh có ít nhất 1 cạnh
            start_node = node
            break

    if start_node is None:
        return True  # đồ thị toàn bộ đỉnh cô lập, xem như liên thông đặc biệt

    visited = set()
    stack = [start_node]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    stack.append(neighbor)

    # Đếm số đỉnh có cạnh
    vertices_with_edges = [v for v in graph if graph[v]]
    return len(visited) == len(vertices_with_edges)

def kiem_tra_euler(graph):
    """Phân loại: Chu trình Euler, Đường đi Euler, hoặc Không Euler"""
    if not kiem_tra_lien_thong(graph):
        return "Đồ thị không liên thông → Không có Euler"

    bac = tinh_bac(graph)
    so_bac_le = sum(1 for v in bac.values() if v % 2 != 0)

    if so_bac_le == 0:
        return "Đồ thị có Chu trình Euler (Eulerian Circuit)"
    elif so_bac_le == 2:
        return "Đồ thị có Đường đi Euler (Eulerian Path)"
    else:
        return "Đồ thị không phải Euler"

# --- Thử nghiệm ---

# Trường hợp 1: Chu trình Euler
graph1 = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

# Trường hợp 2: Đỉnh cô lập
graph2 = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2],
    4: []
}

# Trường hợp 3: Đường đi Euler
graph3 = {
    0: [1],
    1: [0, 2],
    2: [1]
}

print("Graph1:", kiem_tra_euler(graph1))
print("Graph2:", kiem_tra_euler(graph2))
print("Graph3:", kiem_tra_euler(graph3))