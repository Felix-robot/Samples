"""
图的遍历：DFS 与 BFS（基于邻接表表示）

适用：作为最短路、连通分量、拓扑排序等算法的基础。
复杂度：时间 O(V+E)，空间 O(V)
"""

from collections import deque
from typing import Dict, List

Graph = Dict[int, List[int]]  # 邻接表：每个节点映射到一个“相邻节点”列表


def dfs(graph: Graph, start: int) -> List[int]:
    visited = set()       # 记录已访问过的节点，避免重复与死循环
    order: List[int] = [] # 记录访问顺序，便于观察遍历结果

    def helper(u: int) -> None:
        visited.add(u)
        order.append(u)
        for v in graph.get(u, []):  # 遍历与 u 相邻的所有节点
            if v not in visited:
                helper(v)

    helper(start)
    return order


def bfs(graph: Graph, start: int) -> List[int]:
    visited = set([start])          # 起点先标记为已访问
    order: List[int] = []           # 记录访问顺序
    q: deque[int] = deque([start])  # 队列用于按“层”推进遍历
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, []):  # 处理所有邻居
            if v not in visited:
                visited.add(v)
                q.append(v)
    return order


if __name__ == "__main__":
    g: Graph = {
        0: [1, 2],
        1: [2],
        2: [0, 3],
        3: [3],
    }
    print("DFS from 2:", dfs(g, 2))
    print("BFS from 2:", bfs(g, 2))


