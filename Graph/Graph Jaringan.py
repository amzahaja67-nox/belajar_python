from collections import deque


def tambah_perangkat(graph):
    """Menambahkan perangkat (vertex) baru ke dalam graph."""
    nama = input("Masukkan nama perangkat baru: ").strip()
    if not nama:
        print("Nama perangkat tidak boleh kosong.")
        return

    if nama in graph:
        print(f"Perangkat '{nama}' sudah ada di dalam graph.")
    else:
        graph[nama] = []
        print(f"Perangkat '{nama}' berhasil ditambahkan.")


def tambah_koneksi(graph):
    """Menambahkan koneksi dua arah (edge) antarperangkat pada graph."""
    perangkat1 = input("Masukkan nama perangkat pertama: ").strip()
    perangkat2 = input("Masukkan nama perangkat kedua: ").strip()

    if not perangkat1 or not perangkat2:
        print("Nama perangkat tidak boleh kosong.")
        return

    if perangkat1 not in graph:
        print(f"Perangkat '{perangkat1}' tidak ditemukan. Tambahkan perangkat terlebih dahulu.")
        return

    if perangkat2 not in graph:
        print(f"Perangkat '{perangkat2}' tidak ditemukan. Tambahkan perangkat terlebih dahulu.")
        return

    if perangkat1 == perangkat2:
        print("Tidak dapat menghubungkan perangkat dengan dirinya sendiri.")
        return

    if perangkat2 in graph[perangkat1]:
        print(f"Koneksi antara '{perangkat1}' dan '{perangkat2}' sudah ada.")
    else:
        # Koneksi jaringan bersifat dua arah (undirected graph)
        graph[perangkat1].append(perangkat2)
        graph[perangkat2].append(perangkat1)
        print(f"Koneksi antara '{perangkat1}' dan '{perangkat2}' berhasil ditambahkan.")


def tampilkan_graph(graph):
    """Menampilkan seluruh isi graph dalam format Adjacency List."""
    print("\n=== Tampilkan Graph ===")
    if not graph:
        print("Graph masih kosong.")
        return

    lebar = max(len(perangkat) for perangkat in graph)
    for perangkat, tetangga in graph.items():
        daftar_tetangga = ", ".join(tetangga)
        print(f"{perangkat:<{lebar}} : [{daftar_tetangga}]")


def bfs(graph, start):
    """Melakukan traversal Breadth First Search (BFS) menggunakan Queue."""
    if start not in graph:
        return None

    visited = [start]
    queue = deque([start])  # Queue (FIFO) untuk menyimpan antrean perangkat

    while queue:
        perangkat = queue.popleft()
        for tetangga in graph[perangkat]:
            if tetangga not in visited:
                visited.append(tetangga)
                queue.append(tetangga)

    return visited


def dfs(graph, start, visited=None):
    """Melakukan traversal Depth First Search (DFS) menggunakan rekursi."""
    if start not in graph:
        return None

    if visited is None:
        visited = []

    visited.append(start)
    for tetangga in graph[start]:
        if tetangga not in visited:
            dfs(graph, tetangga, visited)

    return visited


def main_menu():
    """Menampilkan menu utama dan menjalankan aplikasi graph jaringan."""
    # Data awal jaringan komputer (Adjacency List menggunakan Dictionary)
    graph = {
        "Router": ["Switch1", "Switch2"],
        "Switch1": ["Router", "PC1", "PC2"],
        "Switch2": ["Router", "Server"],
        "PC1": ["Switch1"],
        "PC2": ["Switch1"],
        "Server": ["Switch2"],
    }

    while True:
        print("\n========================================")
        print("      APLIKASI GRAPH JARINGAN KOMPUTER")
        print("========================================\n")
        print("1. Tambah Perangkat")
        print("2. Tambah Koneksi")
        print("3. Tampilkan Graph")
        print("4. Traversal BFS")
        print("5. Traversal DFS")
        print("6. Keluar\n")

        pilihan = input("Pilih Menu: ").strip()

        if pilihan == "1":
            tambah_perangkat(graph)
        elif pilihan == "2":
            tambah_koneksi(graph)
        elif pilihan == "3":
            tampilkan_graph(graph)
        elif pilihan == "4":
            start = input("Masukkan nama perangkat awal: ").strip()
            if not start:
                print("Nama perangkat awal tidak boleh kosong.")
                continue
            hasil = bfs(graph, start)
            if hasil is None:
                print(f"Perangkat awal '{start}' tidak ditemukan dalam graph.")
            else:
                print(f"\nTraversal BFS dari {start}:")
                print("Urutan:", " → ".join(hasil))
        elif pilihan == "5":
            start = input("Masukkan nama perangkat awal: ").strip()
            if not start:
                print("Nama perangkat awal tidak boleh kosong.")
                continue
            hasil = dfs(graph, start)
            if hasil is None:
                print(f"Perangkat awal '{start}' tidak ditemukan dalam graph.")
            else:
                print(f"\nTraversal DFS dari {start}:")
                print("Urutan:", " → ".join(hasil))
        elif pilihan == "6":
            print("Keluar dari program. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih menu 1 sampai 6.")


if __name__ == "__main__":
    main_menu()
