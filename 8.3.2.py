def xoa_canh(graph, u, v):
    if v in graph.get(u, []):
        graph[u].remove(v)
    if u in graph.get(v, []):
        graph[v].remove(u)
    if not graph.get(u):
        if u in graph:
            del graph[u]
    if not graph.get(v):
        if v in graph:
            del graph[v]


def kiem_tra_do_thi_euler(graph):
    """Kiểm tra xem đồ thị có đủ điều kiện có chu trình Euler không"""
    # Tất cả các đỉnh phải có bậc chẵn
    for neighbors in graph.values():
        if len(neighbors) % 2 != 0:
            return False
    return True


def fleury_don_gian(graph_original, start_vertex=0):
    # Tạo bản sao đồ thị để không làm thay đổi đồ thị gốc
    graph = {node: list(neighbors) for node, neighbors in graph_original.items()}

    # Tính tổng số cạnh ban đầu
    num_edges_total = sum(len(neighbors) for neighbors in graph.values()) // 2

    # Kiểm tra điều kiện Euler trước khi chạy thuật toán
    if not kiem_tra_do_thi_euler(graph_original):
        print("Đồ thị không đủ điều kiện có chu trình Euler.")
        return None

    # Bắt đầu từ đỉnh chỉ định
    current_vertex = start_vertex
    circuit = [current_vertex]

    # Lặp cho đến khi tất cả các cạnh đã được đi qua
    while num_edges_total > 0:
        neighbors = list(graph.get(current_vertex, []))

        if not neighbors:
            break

        # Chọn cạnh đầu tiên có sẵn để đi
        next_vertex = neighbors[0]

        # Xóa cạnh đã chọn khỏi đồ thị
        xoa_canh(graph, current_vertex, next_vertex)
        num_edges_total -= 1

        # Thêm đỉnh tiếp theo vào chu trình và di chuyển đến đỉnh mới
        circuit.append(next_vertex)
        current_vertex = next_vertex

    # Kiểm tra xem chu trình có hợp lệ hay không
    if num_edges_total == 0 and circuit[0] == circuit[-1]:
        print(f"\nTìm thấy chu trình Euler (bắt đầu từ đỉnh {start_vertex}):")
        print(" -> ".join(map(str, circuit)))
        return circuit
    else:
        print("\nKhông tìm thấy chu trình Euler hợp lệ.")
        print(f"Số cạnh còn lại: {num_edges_total}")
        print(f"Chu trình hiện tại: {circuit}")
        return None


# --- Đồ thị mới: hình vuông có 1 đường chéo ---
graph_moi = {
    0: [1, 2, 3],
    1: [0, 2],
    2: [0, 1, 3],
    3: [0, 2]
}

print("\n--- Chạy Thuật toán Fleury (bắt đầu từ đỉnh 0) ---")
fleury_don_gian(graph_moi, start_vertex=0)

print("\n--- Chạy Thuật toán Fleury (bắt đầu từ đỉnh 1) ---")
fleury_don_gian(graph_moi, start_vertex=1)