"""
二分搜索（折半查找）

前提：输入必须是“升序有序”列表！否则结果不正确。
思路：每次取中点比较，将搜索区间减半，直至找到或区间为空。
复杂度：时间 O(log n)，空间 O(1)。
"""

from typing import List


def binary_search(arr: List[int], target: int) -> int:
    """在升序数组中查找 target 的索引，若不存在返回 -1。

    边界处理：循环条件为 left <= right；mid 取整；根据比较结果调整边界。
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11]
    print("查找 7:", binary_search(data, 7))   # 期望输出 3
    print("查找 2:", binary_search(data, 2))   # 期望输出 -1


