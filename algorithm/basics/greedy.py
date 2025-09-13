"""
贪心算法（零基础友好版）

本文件包含两个示例：
1) 区间调度（最多不重叠区间）——按照“最早结束时间优先”进行选择。
2) 找零问题（仅当面额体系满足贪心选择性质时贪心才最优）。

理解贪心：
- 每一步都选择当前看来“最好”的局部解，期望最终得到全局最优解。
- 不是所有问题都适用贪心！只有满足“贪心选择性质”与“最优子结构”的问题才可用贪心保证正确性。

复杂度对比：
- 区间调度：排序 O(n log n)，线性选择 O(n)，总 O(n log n)；空间 O(1)~O(n)
- 找零：遍历面额 O(k)，空间 O(1)
"""

from typing import List, Tuple


def activity_selection(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    """区间调度：给定若干闭区间 [start, end]，选择最多数量的互不重叠区间。

    贪心策略：按结束时间升序排序，依次选择能兼容的最早结束的区间。
    """

    if not intervals:
        return []
    # 关键：将区间按“结束时间”升序排序，越早结束越优（留给后续区间的空间更大）
    intervals_sorted = sorted(intervals, key=lambda x: x[1])
    selected: List[Tuple[int, int]] = []
    current_end = float('-inf')
    for start, end in intervals_sorted:
        if start >= current_end:
            selected.append((start, end))
            current_end = end
    return selected


def coin_change_greedy(amount: int, coins: List[int]) -> List[Tuple[int, int]]:
    """贪心找零（适用于如人民币/美元等标准面额体系）。

    返回 (coin, count) 列表，表示每种面额使用的张数/枚数。
    注意：对任意面额集合，贪心不一定最优；若无贪心性质，可用动态规划。
    """

    result: List[Tuple[int, int]] = []
    remaining = amount
    # 将面额从大到小排序，优先使用大面额（仅在某些面额体系下最优）
    for coin in sorted(coins, reverse=True):
        if coin <= 0:
            continue
        cnt = remaining // coin
        if cnt > 0:
            result.append((coin, cnt))
            remaining -= cnt * coin
        if remaining == 0:
            break
    if remaining != 0:
        # 如果剩余金额无法由给定面额组合出来，提示剩余值
        result.append((0, remaining))
    return result


if __name__ == "__main__":
    # 示例 1：区间调度
    intervals = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7), (8, 9)]
    chosen = activity_selection(intervals)
    print("最多不重叠区间选择:", chosen)

    # 示例 2：找零（以人民币常见面额为例）
    amount = 628
    coins = [100, 50, 20, 10, 5, 1]
    plan = coin_change_greedy(amount, coins)
    print(f"找零 {amount} 的方案:", plan)


