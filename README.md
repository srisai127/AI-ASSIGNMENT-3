# UGV Path Planning Using Dijkstra and A* Algorithms

## Overview

This project focuses on implementing pathfinding techniques for an Unmanned Ground Vehicle (UGV) in a grid-based environment. The objective is to enable the UGV to move from a given start position to a goal position while avoiding obstacles and minimizing the path cost.

The project consists of three implementations:

1. Dynamic environment using A* algorithm
2. Static environment using Dijkstra’s algorithm
3. Static environment using A* algorithm with performance evaluation

---

## 1. Dynamic UGV Navigation (A* Algorithm)

### Description

In this implementation, the UGV operates in a dynamic environment where obstacles can appear during movement. The algorithm continuously recalculates the path to adapt to changes.

### Key Features

* Uses A* algorithm for pathfinding
* Grid size: 20 × 20
* Obstacles generated randomly
* Dynamic obstacle appearance during execution
* Path replanning when obstruction occurs

### Measures of Effectiveness

* Path length
* Number of steps taken
* Number of replans

### Insight

This approach models real-world environments where conditions change unpredictably. The UGV adapts by recomputing the optimal path whenever necessary.

---

## 2. Grid Navigation using Dijkstra’s Algorithm

### Description

This part implements Dijkstra’s algorithm to compute the shortest path in a static grid environment.

### Key Features

* Grid size: 70 × 70
* Random obstacle generation
* Movement restricted to four directions
* Guarantees optimal shortest path

### Insight

Dijkstra’s algorithm explores all possible paths without using any heuristic. It ensures optimality but may take more time compared to heuristic-based approaches.

---

## 3. Static UGV Navigation (A* Algorithm)

### Description

This implementation uses A* algorithm in a static environment where obstacles are known in advance and do not change.

### Key Features

* Grid size: 30 × 60
* Uses Euclidean distance as heuristic
* Supports diagonal movement
* Computes performance metrics

### Measures of Effectiveness

* Total path distance
* Number of steps
* Efficiency percentage (comparison with straight-line distance)
* Execution time

### Insight

A* is more efficient than Dijkstra because it uses heuristic information to guide the search, reducing unnecessary exploration.

---

## Comparison of Approaches

| Algorithm    | Environment | Speed  | Optimality | Special Feature       |
| ------------ | ----------- | ------ | ---------- | --------------------- |
| A* (Dynamic) | Dynamic     | Fast   | Optimal    | Replanning capability |
| Dijkstra     | Static      | Slower | Optimal    | No heuristic used     |
| A* (Static)  | Static      | Fast   | Optimal    | Efficiency evaluation |

---

## Conclusion

This project demonstrates the application of pathfinding algorithms for UGV navigation under both static and dynamic conditions. A* proves to be efficient due to heuristic guidance, while Dijkstra guarantees optimal solutions without heuristics. Dynamic environments introduce additional complexity, requiring continuous replanning for effective navigation.

---

## Future Scope

* Integration with real-world map data
* Implementation of advanced algorithms such as D* Lite
* Visualization using graphical interfaces
