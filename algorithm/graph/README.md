# 🕸️ 图论算法

本目录包含图论中的核心算法：图遍历、最短路径、最小生成树、拓扑排序。

## 📁 文件说明

### `traversal.py` - 图遍历
- **DFS（深度优先）**：递归实现，适合路径搜索
- **BFS（广度优先）**：队列实现，适合最短路径（无权图）

**复杂度**：O(V+E) 时间，O(V) 空间

### `shortest_paths.py` - 最短路径算法
- **Dijkstra**：单源最短路，边权非负，O((V+E)log V)
- **Bellman-Ford**：单源最短路，可处理负权边，O(VE)
- **Floyd-Warshall**：多源最短路，所有点对，O(V³)

**特色**：可替换堆接口，支持二叉堆与斐波那契堆对比

### `mst_toposort.py` - 最小生成树与拓扑排序
- **Prim 算法**：适合稠密图，O(V²) 或 O((V+E)log V)
- **Kruskal 算法**：适合稀疏图，O(E log E)
- **拓扑排序**：DAG 的线性排序，O(V+E)

## 🚀 运行示例

```bash
# 图遍历
python traversal.py

# 最短路径
python shortest_paths.py

# 最小生成树与拓扑排序
python mst_toposort.py
```

## 🎯 学习重点

1. **图表示**：邻接表 vs 邻接矩阵
2. **遍历策略**：DFS 深度优先 vs BFS 广度优先
3. **最短路径**：单源 vs 多源，正权 vs 负权
4. **生成树**：最小权重连通子图
5. **拓扑排序**：有向无环图的线性排序

## 📊 算法对比

| 算法 | 时间复杂度 | 空间复杂度 | 适用场景 |
|------|------------|------------|----------|
| DFS/BFS | O(V+E) | O(V) | 图遍历、连通性 |
| Dijkstra | O((V+E)log V) | O(V) | 单源最短路（正权） |
| Bellman-Ford | O(VE) | O(V) | 单源最短路（负权） |
| Floyd-Warshall | O(V³) | O(V²) | 多源最短路 |
| Prim | O(V²) | O(V) | 最小生成树（稠密图） |
| Kruskal | O(E log E) | O(V) | 最小生成树（稀疏图） |

## 🔧 实际应用

- **网络路由**：Dijkstra 算法
- **地图导航**：最短路径规划
- **网络布线**：最小生成树
- **任务调度**：拓扑排序
- **社交网络**：BFS 好友推荐

## 📚 扩展阅读

- [图论](https://zh.wikipedia.org/wiki/图论)
- [最短路径问题](https://zh.wikipedia.org/wiki/最短路径问题)
- [最小生成树](https://zh.wikipedia.org/wiki/最小生成树)
