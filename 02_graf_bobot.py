import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

# Tambahkan edge dengan bobot sesuai studi kasus
G.add_edge("Kos", "Minimarket", weight=2)
G.add_edge("Minimarket", "Kampus", weight=3)
G.add_edge("Kampus", "Pom Bensin", weight=4)
G.add_edge("Kos", "Pom Bensin", weight=5)

pos = nx.spring_layout(G, seed=42)

# 2. Graf Berbobot
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color="lightblue",
    node_size=1500,
    font_size=10
)

# Mengambil bobot edge
labels = nx.get_edge_attributes(G, "weight")

# Menampilkan bobot edge
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels
)

plt.title("Graf Berbobot - Studi Kasus")
plt.axis("off")
plt.show()
