"""
归并排序（Merge Sort）

特点与复杂度：
- 时间复杂度：O(n log n)
- 空间复杂度：O(n) 需要额外临时数组
- 稳定性：稳定
- 适用：需要稳定性、外部排序
"""

from typing import List


def merge(left: List[int], right: List[int]) -> List[int]:
    """合并两个有序列表，得到一个更大的有序列表。

    稳定性：当 left[i] == right[j] 时，先取 left，保证相等元素的相对顺序不变。
    """
    result: List[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # 将剩余元素追加
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr: List[int]) -> List[int]:
    """分治：不断二分数组，分别排序后合并。"""
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid])
    right_sorted = merge_sort(arr[mid:])
    return merge(left_sorted, right_sorted)


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("归并排序:", merge_sort(data))


