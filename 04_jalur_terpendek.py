import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

# Tambahkan edge dengan bobot sesuai studi kasus
G.add_edge("Kos", "Minimarket", weight=2)
G.add_edge("Minimarket", "Kampus", weight=3)
G.add_edge("Kampus", "Pom Bensin", weight=4)
G.add_edge("Kos", "Pom Bensin", weight=5)

pos = nx.spring_layout(G, seed=42)
labels = nx.get_edge_attributes(G, "weight")

# 4. Menentukan jalur terpendek dari Kos ke Kampus
sp = nx.shortest_path(
    G,
    source="Kos",
    target="Kampus",
    weight="weight"
)

# Menghitung total bobot jalur
total = nx.shortest_path_length(
    G,
    source="Kos",
    target="Kampus",
    weight="weight"
)

print("Shortest Path:", sp)
print("Total Bobot:", total)

# Membuat daftar edge pada shortest path
path_edges = list(zip(sp[:-1], sp[1:]))

# Memberikan warna berbeda pada edge
edge_colors = [
    "red" if (u, v) in path_edges or (v, u) in path_edges
    else "lightgray"
    for u, v in G.edges()
]

# Mengatur ketebalan edge
edge_widths = [
    4 if (u, v) in path_edges or (v, u) in path_edges
    else 1.5
    for u, v in G.edges()
]

# Menggambar graf dengan highlight shortest path
nx.draw(
    G,
    pos,
    edge_color=edge_colors,
    width=edge_widths,
    with_labels=True,
    node_color="lightblue",
    node_size=1500,
    font_size=10
)

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels
)

plt.title("Shortest Path Kos ke Kampus")
plt.axis("off")
plt.show()
