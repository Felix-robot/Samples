"""
冒泡排序（Bubble Sort）

特点与复杂度：
- 时间复杂度：O(n^2)
- 空间复杂度：O(1)
- 稳定性：稳定
- 适用：教学示例、数据量极小
"""

from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
    """原地冒泡排序：相邻元素两两比较，将较大者逐步“冒泡”到右侧。

    小优化：若某一轮未发生交换，说明序列已整体有序，可提前结束。
    """
    n = len(arr)
    a = arr[:]  # 复制，避免修改原数组
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:  # 若某一轮无交换，说明已排序
            break
    return a


if __name__ == "__main__":
    data = [5, 1, 4, 2, 8]
    print("冒泡排序:", bubble_sort(data))


