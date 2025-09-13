"""
选择排序（Selection Sort）

特点与复杂度：
- 时间复杂度：O(n^2)
- 空间复杂度：O(1)
- 稳定性：不稳定（相等元素可能交换次序）
- 适用：教学示例、数据量极小，交换次数较少
"""

from typing import List


def selection_sort(arr: List[int]) -> List[int]:
    """每一轮选择最小元素，放到未排序区间的起始位置。

    注意：由于会与最小元素交换位置，可能打乱相等元素的相对次序（不稳定）。
    """
    a = arr[:]
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
    return a


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11]
    print("选择排序:", selection_sort(data))


