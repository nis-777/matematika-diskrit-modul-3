import networkx as nx
import matplotlib.pyplot as plt

g = nx.Graph()
g.add_nodes_from(["Kos", "Minimarket", "Kampus", "Pom Bensin"])
g.add_edges_from([
    ("Kos", "Minimarket"),
    ("Minimarket", "Kampus"),
    ("Kos", "Pom Bensin"),
    ("Pom Bensin", "Kampus")
])

pos = {
    "Kos": (0, 1),
    "Minimarket": (1, 2),
    "Pom Bensin": (1, 0),
    "Kampus": (2, 1)
}

nx.draw(
    g, pos,
    with_labels=True,
    node_color="lightblue",
    node_size=1800,
    font_size=10,
    font_weight="bold",
    edge_color="gray",
    width=2
)

plt.title("Graf Biasa: Kos, Minimarket, Kampus, dan Pom Bensin")
plt.axis("off")
plt.show()
