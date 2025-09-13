"""
堆排序（Heap Sort）

特点与复杂度：
- 时间复杂度：O(n log n)
- 空间复杂度：O(1)（原地，大顶堆）
- 稳定性：不稳定
- 适用：空间有限场景；Top K 问题（结合堆更常见）
"""

from typing import List


def heapify(a: List[int], n: int, i: int) -> None:
    """在索引 i 处下沉调整，确保以 i 为根的子树满足大顶堆性质。

    大顶堆性质：每个节点的值 >= 其孩子的值。若不满足，则将较大的孩子与当前节点交换并继续下沉。
    """
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)


def heap_sort(arr: List[int]) -> List[int]:
    """先建堆（O(n)），再反复将堆顶与末尾交换并缩小堆。"""
    a = arr[:]
    n = len(a)
    # 建堆：从最后一个非叶子节点开始下沉
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)
    # 排序：将最大值放到末尾，缩小堆，再调整
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(a, end, 0)
    return a


if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]
    print("堆排序:", heap_sort(data))


