"""
最短路径算法：Dijkstra、Bellman-Ford、Floyd-Warshall

适用：
- Dijkstra：边权非负的单源最短路
  - 使用二叉堆（binary heap）优先队列：O((V+E) log V)
  - 理论上使用斐波那契堆（Fibonacci heap）：O(E + V log V)，但实现常数大、多数工程场景二叉堆更快
- Bellman-Ford：可处理负权边与检测负环，复杂度 O(VE)
- Floyd-Warshall：多源最短路（所有点对），复杂度 O(V^3)
"""

from typing import Dict, List, Tuple, Optional
import heapq

GraphW = Dict[int, List[Tuple[int, int]]]  # 节点 -> [(相邻节点, 边权重), ...]

# --- 可替换堆接口 ---
class MinPQ:
    """最小优先队列接口的二叉堆实现（默认）。

    若要替换为其他 PQ（例如斐波那契堆），实现 push/pop 并保持相同 API 即可。
    """

    def __init__(self):
        self._h: List[Tuple[int, int]] = []

    def push(self, item: Tuple[int, int]) -> None:
        heapq.heappush(self._h, item)

    def pop(self) -> Tuple[int, int]:
        return heapq.heappop(self._h)

    def __len__(self) -> int:
        return len(self._h)


def dijkstra(graph: GraphW, start: int, pq: Optional[MinPQ] = None) -> Dict[int, int]:
    INF = 10**18
    dist = {u: INF for u in graph}
    dist[start] = 0
    queue = pq or MinPQ()
    queue.push((0, start))  # (距离, 节点)
    while len(queue):
        d, u = queue.pop()
        if d != dist[u]:  # 若从堆中弹出的条目不是“最新最短距离”，则忽略（懒惰删除）
            continue  # 过期条目
        for v, w in graph.get(u, []):
            if w < 0:  # Dijkstra 不允许负权边，否则会得到错误结果
                raise ValueError("Dijkstra 不允许负权边")
            nd = d + w
            if nd < dist.get(v, INF):
                dist[v] = nd
                queue.push((nd, v))
    return dist


def bellman_ford(n: int, edges: List[Tuple[int, int, int]], start: int) -> Tuple[Dict[int, int], bool]:
    INF = 10**18
    dist = {i: INF for i in range(n)}
    dist[start] = 0
    # 松弛 n-1 轮：不断尝试用更短的路径更新 dist
    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                updated = True
        if not updated:
            break
    # 检测负环：若还能继续变小，说明存在负权环
    has_negative_cycle = False
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            has_negative_cycle = True
            break
    return dist, has_negative_cycle


def floyd_warshall(n: int, adj_matrix: List[List[int]]) -> List[List[int]]:
    # 复制一份作为距离矩阵
    dist = [row[:] for row in adj_matrix]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


if __name__ == "__main__":
    # Dijkstra 示例
    g: GraphW = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [],
    }
    print("Dijkstra from 0:", dijkstra(g, 0))

    # Bellman-Ford 示例（含负权边）
    n = 5
    edges = [
        (0, 1, 6), (0, 2, 7), (1, 2, 8), (1, 3, 5), (1, 4, -4),
        (2, 3, -3), (2, 4, 9), (3, 1, -2), (4, 3, 7)
    ]
    dist, neg = bellman_ford(n, edges, 0)
    print("Bellman-Ford from 0:", dist, "负环:", neg)

    # Floyd-Warshall 示例
    INF = 10**6
    mat = [
        [0, 3, INF, 7],
        [8, 0, 2, INF],
        [5, INF, 0, 1],
        [2, INF, INF, 0],
    ]
    print("Floyd-Warshall 短路矩阵:")
    for row in floyd_warshall(4, mat):
        print(row)


