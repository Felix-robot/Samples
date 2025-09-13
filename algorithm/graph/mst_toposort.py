"""
最小生成树（Prim/Kruskal）与拓扑排序（Kahn 算法）

应用：网络布线、电路设计、聚类分析；任务调度、课程安排、依赖管理。
"""

from typing import List, Tuple, Dict
from collections import defaultdict, deque


def prim_mst(n: int, edges: List[Tuple[int, int, int]]) -> List[Tuple[int, int, int]]:
    """Prim 算法（适合稠密图）：基于邻接表的简单实现，复杂度 O(n^2)（可用堆优化到 O((V+E) log V)）。

    思路：从任意起点开始，每次将“代价最小”的边连接一个新节点到生成树中。
    """
    adj: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    in_mst = [False] * n
    key = [10**18] * n
    parent = [-1] * n
    key[0] = 0

    for _ in range(n):
        u = -1
        for i in range(n):
            if not in_mst[i] and (u == -1 or key[i] < key[u]):
                u = i
        in_mst[u] = True
        for v, w in adj[u]:
            if not in_mst[v] and w < key[v]:
                key[v] = w
                parent[v] = u

    mst = []
    for v in range(1, n):
        if parent[v] != -1:
            mst.append((parent[v], v, key[v]))
    return mst


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True  # 合并成功，表示这条边未构成环


def kruskal_mst(n: int, edges: List[Tuple[int, int, int]]) -> List[Tuple[int, int, int]]:
    """Kruskal（适合稀疏图）：按权重从小到大加边，不构成环则加入。复杂度 O(E log E)。

    关键：用并查集（DSU）判断加边是否会形成环。
    """
    dsu = DSU(n)
    mst: List[Tuple[int, int, int]] = []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst.append((u, v, w))
        if len(mst) == n - 1:
            break
    return mst


def topo_sort_kahn(n: int, edges: List[Tuple[int, int]]) -> List[int]:
    """拓扑排序（Kahn）：入度为 0 的点入队，逐步删除其出边。适用于 DAG。

    若最终输出的顶点数量 < n，则图中存在环，因此无法拓扑排序。
    """
    indeg = [0] * n
    adj: Dict[int, List[int]] = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    q = deque([i for i in range(n) if indeg[i] == 0])
    order: List[int] = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(order) != n:
        raise ValueError("图中存在环，无法进行拓扑排序")
    return order


if __name__ == "__main__":
    # MST 示例
    n = 4
    edges_w = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
    print("Prim MST:", prim_mst(n, edges_w))
    print("Kruskal MST:", kruskal_mst(n, edges_w))

    # 拓扑排序示例（DAG）
    n2 = 6
    edges_dag = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    print("拓扑排序:", topo_sort_kahn(n2, edges_dag))


