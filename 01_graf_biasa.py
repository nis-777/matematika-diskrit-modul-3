import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

# Tambahkan edge sesuai studi kasus
G.add_edge("Kos", "Minimarket", weight=2)
G.add_edge("Minimarket", "Kampus", weight=3)
G.add_edge("Kampus", "Pom Bensin", weight=4)
G.add_edge("Kos", "Pom Bensin", weight=5)

# 1. Graf Tak Berbobot (Visualisasi Dasar)
pos = nx.spring_layout(G, seed=42)
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color="lightblue",
    node_size=1500,
    font_size=10
)
plt.title("Graf Tak Berbobot - Studi Kasus")
plt.axis("off")
plt.show()
