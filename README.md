# 🌐 Graph Traversal Algorithms in Python (DFS, BFS, Connected Components)

A Python implementation of fundamental **graph traversal algorithms** including **Depth-First Search (DFS)**, **Breadth-First Search (BFS)**, and **Connected Components detection** using an **undirected graph** read from a file.

This project is designed for educational and academic purposes to demonstrate core concepts in:

* Graph Theory
* Data Structures
* Algorithms
* Computer Science fundamentals

---

## ✨ Features

* 📂 Graph loading from file (`graph.txt`)
* 🧠 DFS (Recursive implementation)
* 🧱 DFS (Stack-based iterative implementation)
* 🌊 BFS (Queue-based traversal)
* 🔗 Connected Components detection
* 📋 Adjacency List representation
* ⚡ Efficient traversal using standard data structures

---

## 🏗️ Project Structure

```
graph-traversal-algorithms/
│
├── main.py
├── graph.txt
└── README.md
```

---

## ⚙️ Requirements

* Python 3.x
* No external libraries required

---

## 📄 graph.txt Format

```
V E
u1 v1
u2 v2
u3 v3
...
```

### Example:

```
6 5
0 1
0 2
1 3
3 4
4 5
```

---

## ▶️ How to Run

```bash
python main.py
```

---

## 🧠 Algorithms Implemented

### Depth-First Search (DFS)

* Recursive version
* Stack-based iterative version

### Breadth-First Search (BFS)

* Queue-based traversal using `deque`

### Connected Components

* Component counting using DFS traversal

---

## 🧩 Example Output

```
Adjacency List:
0 -> [1, 2]
1 -> [0, 3]
2 -> [0]
3 -> [1, 4]
4 -> [3, 5]
5 -> [4]

DFS Recursive Order: [0, 1, 3, 4, 5, 2]
DFS Using Stack Order: [0, 1, 3, 4, 5, 2]
BFS Order: [0, 1, 2, 3, 4, 5]

Number of Connected Components: 1
```

---

## 🎯 Use Cases

* Data Structures & Algorithms learning
* Graph theory education
* Computer Science courses
* Competitive programming training
* AI graph fundamentals
* Network traversal simulation
* Educational software projects

---

## 🚀 Future Enhancements

* Directed graph support
* Weighted graph support
* Graph visualization
* GUI interface
* Graph plotting
* A* and Dijkstra integration
* Large graph optimization
* File export of traversal results

---

## 👩‍💻 Author

**Shereen Alaa**
Machine Learning Engineer
AI & Educational Software Developer

---

## 📄 License

Open-source project for educational and academic use.
