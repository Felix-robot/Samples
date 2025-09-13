"""
插入排序（Insertion Sort）

特点与复杂度：
- 时间复杂度：O(n^2)（近乎有序时趋近 O(n)）
- 空间复杂度：O(1)
- 稳定性：稳定
- 适用：小规模或部分有序的数据
"""

from typing import List


def insertion_sort(arr: List[int]) -> List[int]:
    """通过将每个元素插入到已排序子数组的正确位置实现排序。

    特点：对“近乎有序”的数据非常高效；且是稳定排序（相等元素相对次序不变）。
    """
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


if __name__ == "__main__":
    data = [12, 11, 13, 5, 6]
    print("插入排序:", insertion_sort(data))


