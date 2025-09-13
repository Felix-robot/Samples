"""
KMP 字符串匹配算法（Knuth-Morris-Pratt）

目标：在文本 text 中查找模式 pattern 的出现位置，时间复杂度 O(n+m)。
核心：预处理 pattern 构建 lps（最长真前后缀表），在匹配失败时无需回退 text，只回退 pattern。
"""

from typing import List


def build_lps(pattern: str) -> List[int]:
    """构建 LPS（最长真前后缀）数组：lps[i] 表示 pattern[0..i] 的最长真前后缀长度。"""
    lps = [0] * len(pattern)
    length = 0  # 当前最长前后缀长度
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]  # 回退到更短的前后缀
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """返回 pattern 在 text 中所有出现的起始下标。若 pattern 为空返回空列表。"""
    if not pattern:
        return []
    lps = build_lps(pattern)
    res: List[int] = []
    i = j = 0  # i: text 指针, j: pattern 指针
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                res.append(i - j)
                j = lps[j - 1]
        else:
            if j > 0:
                j = lps[j - 1]
            else:
                i += 1
    return res


if __name__ == "__main__":
    print(kmp_search("ababcababcac", "ababc"))  # 期望 [0, 5]


