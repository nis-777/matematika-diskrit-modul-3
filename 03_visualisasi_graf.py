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

# 3. Visualisasi Komponen Graf
nx.draw_networkx_edges(
    G,
    pos,
    edge_color="gray",
    width=2
)

nx.draw_networkx_nodes(
    G,
    pos,
    node_color="lightblue",
    node_size=1500
)

nx.draw_networkx_labels(G, pos, font_size=10)

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels,
    font_color="darkred"
)

plt.title("Visualisasi Komponen Graf - Studi Kasus")
plt.axis("off")
plt.show()
