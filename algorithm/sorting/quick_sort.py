"""
快速排序（Quick Sort）

特点与复杂度：
- 平均时间复杂度：O(n log n)
- 最坏时间复杂度：O(n^2)（如已近乎有序且选择了劣质枢轴）
- 空间复杂度：O(log n)（递归栈，平均情况）
- 稳定性：不稳定
- 适用：通用且高效，广泛应用
"""

from typing import List
import random


def quick_sort(arr: List[int]) -> List[int]:
    """递归分治：随机选择枢轴，分成小于、等于、大于三部分，再递归排序。

    随机枢轴有助于避免在“近乎有序”的输入上退化为 O(n^2)。
    """
    if len(arr) <= 1:
        return arr[:]
    pivot = random.choice(arr)
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


if __name__ == "__main__":
    data = [10, 7, 8, 9, 1, 5]
    print("快速排序:", quick_sort(data))


