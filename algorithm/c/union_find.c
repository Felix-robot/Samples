/*
 * 并查集（C 版本）：路径压缩 + 按秩合并
 * 用于与 Python 版本对比性能与内存管理差异。
 * 编译：
 *   gcc -O2 -std=c11 -o union_find union_find.c
 */
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *parent;
    int *rank;
    int n;
} UnionFind;

UnionFind *uf_create(int n) {
    UnionFind *uf = (UnionFind *)malloc(sizeof(UnionFind));
    uf->n = n;
    uf->parent = (int *)malloc(sizeof(int) * n);
    uf->rank = (int *)calloc(n, sizeof(int));
    for (int i = 0; i < n; ++i) uf->parent[i] = i;
    return uf;
}

int uf_find(UnionFind *uf, int x) {
    if (uf->parent[x] != x) {
        uf->parent[x] = uf_find(uf, uf->parent[x]);
    }
    return uf->parent[x];
}

int uf_union(UnionFind *uf, int x, int y) {
    int rx = uf_find(uf, x);
    int ry = uf_find(uf, y);
    if (rx == ry) return 0; /* 已同一集合 */
    if (uf->rank[rx] < uf->rank[ry]) {
        uf->parent[rx] = ry;
    } else if (uf->rank[rx] > uf->rank[ry]) {
        uf->parent[ry] = rx;
    } else {
        uf->parent[ry] = rx;
        uf->rank[rx]++;
    }
    return 1; /* 合并成功 */
}

void uf_free(UnionFind *uf) {
    if (!uf) return;
    free(uf->parent);
    free(uf->rank);
    free(uf);
}

int main(void) {
    UnionFind *uf = uf_create(5);
    printf("union(0,1) %d\n", uf_union(uf, 0, 1));
    printf("union(1,2) %d\n", uf_union(uf, 1, 2));
    printf("find(2) %d\n", uf_find(uf, 2));
    printf("union(0,2) %d\n", uf_union(uf, 0, 2));
    uf_free(uf);
    return 0;
}


