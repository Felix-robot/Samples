"""
并查集（Disjoint Set Union, DSU / Union-Find）——路径压缩 + 按秩合并

用途：动态维护若干不相交集合，支持“查询两个元素是否同属一集合（find）”与“合并两个集合（union）”。
应用：Kruskal 最小生成树、连通分量问题、等价关系合并等。
复杂度：单次操作的均摊时间近似 O(1)（严格意义为 α(n)，阿克曼函数的反函数）。
"""

from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent: List[int] = list(range(n))  # 初始时每个元素的父节点是自己
        self.rank: List[int] = [0] * n           # 近似树高，用于按秩合并

    def find(self, x: int) -> int:
        """查找元素 x 所在集合的代表（根）。带路径压缩。"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # 路径压缩：让节点直接挂到根上
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """将 x 与 y 合并到同一集合；若原本就同集则返回 False，否则 True。"""
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        # 按秩合并：将“矮”树挂到“高”树下，避免退化
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True


if __name__ == "__main__":
    uf = UnionFind(5)
    print("union(0,1)", uf.union(0, 1))
    print("union(1,2)", uf.union(1, 2))
    print("find(2)", uf.find(2))
    print("union(0,2)", uf.union(0, 2))  # 同集，返回 False


