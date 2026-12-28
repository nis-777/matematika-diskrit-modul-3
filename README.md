# Teori Graf dan Algoritma Graf

**Nama:** Luluk Annisa  
**NIM:** 260306011  
**Kelas:** 1B  

## Tujuan Repositori

Repository ini berisi hasil praktikum Matematika Diskrit Modul 3 dengan topik **Teori Graf dan Algoritma Graf**. Repository ini dibuat untuk memenuhi tugas praktikum mata kuliah Matematika Diskrit (Modul 3). Tujuannya adalah:

1. Memahami konsep dasar graf sebagai pasangan himpunan vertex dan edge, menentukan degree setiap vertex, serta memverifikasinya menggunakan Handshaking Lemma.
2. Mengidentifikasi berbagai jenis dan sifat graf, meliputi graf berarah, tidak berarah, berbobot, sederhana, lengkap ($K_n$), keterhubungan (*connectivity*), *path*, dan *cycle*.
3. Mempresentasikan struktur graf ke dalam pemrograman Python menggunakan *adjacency matrix* (dengan pustaka NumPy) dan *adjacency list* (dengan *dictionary*).
4. Mengimplementasikan algoritma penelusuran graf (*graph traversal*) menggunakan metode *Breadth-First Search* (BFS) dan *Depth-First Search* (DFS).
5. Mengimplementasikan algoritma Dijkstra dengan mekanisme relaksasi *edge* untuk menyelesaikan permasalahan *shortest path*.
6. Memodelkan permasalahan jaringan dunia nyata ke dalam bentuk graf serta memvisualisasikannya menggunakan pustaka NetworkX dan Matplotlib.

## Studi Kasus

Analisis jaringan graf dengan 4 titik (*vertex*) yang mewakili lokasi: **Kos, Minimarket, Kampus, dan Pom Bensin**.

* **Vertex ($|V| = 4$):** `{Kos, Minimarket, Kampus, Pom Bensin}`
* **Edge ($|E| = 4$):**
  * **Graf Tak Berbobot:** `{(Kos, Minimarket), (Minimarket, Kampus), (Kampus, Pom Bensin), (Kos, Pom Bensin)}`
  * **Graf Berbobot:** `{(Kos, Minimarket, 2), (Minimarket, Kampus, 3), (Kampus, Pom Bensin, 4), (Kos, Pom Bensin, 5)}`
* **Degree:** `{(Kos = 2), (Minimarket = 2), (Kampus = 2), (Pom Bensin = 2)}`

### Adjacency Matrix

#### 1. Graf Tak Berbobot
| | Kos | Minimarket | Kampus | Pom Bensin |
| :--- | :---: | :---: | :---: | :---: |
| **Kos** | 0 | 1 | 0 | 1 |
| **Minimarket** | 1 | 0 | 1 | 0 |
| **Kampus** | 0 | 1 | 0 | 1 |
| **Pom Bensin** | 1 | 0 | 1 | 0 |

#### 2. Graf Berbobot
| | Kos | Minimarket | Kampus | Pom Bensin |
| :--- | :---: | :---: | :---: | :---: |
| **Kos** | 0 | 2 | 0 | 5 |
| **Minimarket** | 2 | 0 | 3 | 0 |
| **Kampus** | 0 | 3 | 0 | 4 |
| **Pom Bensin** | 5 | 0 | 4 | 0 |

### Hasil Shortest Path (Dijkstra)
* **Rute Terpendek (Kos ke Kampus):** `['Kos', 'Minimarket', 'Kampus']`
* **Total Bobot:** `5` (hasil penjumlahan bobot $2 + 3$)
