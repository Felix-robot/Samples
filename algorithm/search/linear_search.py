"""
线性搜索（顺序查找）

思路：从第一个元素开始，依次与目标比较；如果相等则返回索引；直到末尾仍未找到则返回 -1。
复杂度：时间 O(n)，空间 O(1)。适合小规模或未排序的列表。
"""

from typing import List, Any


def linear_search(arr: List[Any], target: Any) -> int:
    """在线性时间内查找目标元素，找到则返回索引，否则返回 -1。

    注意：若元素重复，返回首次出现的索引；若列表很大或已排序，应考虑二分搜索等更快方法。
    """
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1


if __name__ == "__main__":
    data = [3, 5, 2, 9, 1]
    print("查找 9:", linear_search(data, 9))  # 期望输出 3
    print("查找 7:", linear_search(data, 7))  # 期望输出 -1


