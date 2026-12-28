import networkx as nx
import matplotlib.pyplot as plt

# Membuat graf berbobot
g = nx.Graph()

# Bobot jarak dalam kilometer (total Kos -> Minimarket -> Kampus = 5)
g.add_weighted_edges_from([
    ("Kos", "Minimarket", 2),
    ("Minimarket", "Kampus", 3),
    ("Kos", "Pom Bensin", 4),
    ("Pom Bensin", "Kampus", 4)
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

# Menampilkan bobot pada setiap sisi
labels = nx.get_edge_attributes(g, "weight")
nx.draw_networkx_edge_labels(g, pos, edge_labels=labels)

plt.title("Graf Berbobot: Jarak Antar Lokasi (km)")
plt.axis("off")
plt.show()
