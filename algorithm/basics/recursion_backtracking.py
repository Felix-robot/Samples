"""
递归与回溯（零基础友好版）

内容：
1) 递归：计算斐波那契数列（含记忆化）示例，展示自顶向下分解子问题
2) 回溯：经典 N 皇后（N-Queens）问题，搜索所有可行解

复杂度分析：
- 递归（普通斐波那契）：时间 O(2^n)，空间 O(n)
- 递归（记忆化）：   时间 O(n)，   空间 O(n)
- 回溯（N 皇后）：   近似 O(N!)，空间 O(N)
"""

from typing import List, Dict, Optional


def fib_recursive(n: int) -> int:
    """朴素递归求斐波那契 F(n)：定义 F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)。

    演示递归思想，但效率低（重复子问题很多）。
    """

    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memo(n: int, memo: Optional[Dict[int, int]] = None) -> int:
    """记忆化递归（自顶向下 DP）：用字典缓存已计算的结果，避免重复计算。

    兼容 Python 3.9：将 `Dict[int, int] | None` 替换为 `Optional[Dict[int, int]]`。
    """

    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def solve_n_queens(n: int) -> List[List[str]]:
    """用回溯法求解 N 皇后：在 n×n 棋盘上放置 n 个皇后，互不攻击。

    回溯思路：一行一行地尝试放皇后，遇到冲突就撤销（回退）并尝试下一列。
    """

    board = [["."] * n for _ in range(n)]  # 初始化空棋盘
    cols = set()   # 列上是否已有皇后（同列冲突）
    diag1 = set()  # 主对角线（r - c 相同则同一主对角线）
    diag2 = set()  # 副对角线（r + c 相同则同一副对角线）
    solutions: List[List[str]] = []

    def backtrack(row: int) -> None:
        if row == n:
            # 将当前棋盘加入解集中
            solutions.append(["".join(r) for r in board])
            return
        for col in range(n):  # 尝试将当前行的皇后放到每一列
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue  # 冲突，跳过该列
            # 选择：在 (row, col) 放置皇后
            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            # 递归处理下一行
            backtrack(row + 1)

            # 撤销选择（回溯）
            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return solutions


if __name__ == "__main__":
    # 递归：对比朴素递归与记忆化效率（小 n 演示）
    n = 10
    print(f"fib_recursive({n}) =", fib_recursive(n))
    print(f"fib_memo({n}) =", fib_memo(n))

    # 回溯：求解 N 皇后
    N = 4
    sols = solve_n_queens(N)
    print(f"N={N} 皇后解的数量:", len(sols))
    for s in sols:
        for row in s:
            print(row)
        print("-")


