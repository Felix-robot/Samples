"""
DFS 与 BFS 示例（零基础友好版）

本文件包含：
1) 深度优先搜索 DFS：使用 递归 与 栈 两种写法遍历二叉树（先序遍历）
2) 广度优先搜索 BFS：使用 队列 进行 层序遍历（Level Order）

知识要点：
- DFS 更像“走到底再回头”，适合需要走到叶子再处理的问题（如回溯、拓扑排序等）。
- BFS 像“按圈扩散”，适合按层次或寻找最短步数的问题（无权图最短路）。

复杂度：
- 时间：O(N) —— 每个节点最多被访问一次。
- 空间：
  - DFS 递归：最坏 O(H)（H 为树高；退化为链时 H=N）。
  - BFS 队列：最坏 O(W)（W 为某一层的最大节点数）。
"""

from collections import deque
from typing import Optional, List


class TreeNode:
    """二叉树节点的定义。

    字段说明：
    - value: 节点存放的值（本例使用 int）
    - left: 左子节点（可能不存在，用 None 表示）
    - right: 右子节点（可能不存在，用 None 表示）
    """

    def __init__(self, value: int, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.value = value
        self.left = left
        self.right = right


def dfs_recursive(root: Optional[TreeNode]) -> List[int]:
    """使用递归进行深度优先遍历（先序：根 -> 左 -> 右）。

    递归的思想：函数调用自身来处理子问题，直到遇到空节点为止。
    """

    result: List[int] = []

    def helper(node: Optional[TreeNode]) -> None:
        if node is None:
            return  # 递归终止条件：空节点无需处理
        # 先序顺序很重要：先“记录根”，再处理左右孩子
        result.append(node.value)
        helper(node.left)   # 递归遍历左子树
        helper(node.right)  # 递归遍历右子树

    helper(root)
    return result


def dfs_with_stack(root: Optional[TreeNode]) -> List[int]:
    """使用显式栈实现深度优先遍历（先序）。

    栈（后进先出）模拟了系统调用栈的过程，避免了递归可能导致的栈溢出。
    """

    if root is None:
        return []
    result: List[int] = []
    stack: List[TreeNode] = [root]  # 初始化栈，放入根节点
    while stack:
        node = stack.pop()  # 弹出当前最顶部的节点
        result.append(node.value)  # 访问当前节点（记录其值）
        # 注意顺序：由于栈是“后进先出”，想要先处理左子树，需要先压入右再压入左
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result


def bfs_level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """使用队列进行广度优先遍历（层序遍历）。

    队列（先进先出）保证我们是一层一层地访问节点，适合寻找无权图的最短路径或树的层序输出。
    返回值是一个二维列表，每个内层列表存放一层的所有节点值。
    """

    levels: List[List[int]] = []
    if root is None:
        return levels

    queue: deque[TreeNode] = deque([root])  # 队列先进先出，确保“按层”访问
    while queue:
        level_size = len(queue)  # 记录“当前层”的节点数量，避免本层循环中处理到新入队的下一层
        current_level: List[int] = []
        for _ in range(level_size):
            node = queue.popleft()  # 取出本层的一个节点
            current_level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(current_level)
    return levels


def build_sample_tree() -> TreeNode:
    """构建一棵示例二叉树：

            1
           / \
          2   3
         / \   \
        4   5   6
    """

    node4 = TreeNode(4)
    node5 = TreeNode(5)
    node6 = TreeNode(6)
    node2 = TreeNode(2, node4, node5)
    node3 = TreeNode(3, None, node6)
    root = TreeNode(1, node2, node3)
    return root


if __name__ == "__main__":
    # 构建示例树
    root = build_sample_tree()

    # 1) DFS（递归）
    print("DFS 递归先序遍历:", dfs_recursive(root))

    # 2) DFS（栈）
    print("DFS 栈先序遍历:", dfs_with_stack(root))

    # 3) BFS（层序）
    print("BFS 层序遍历:", bfs_level_order(root))


