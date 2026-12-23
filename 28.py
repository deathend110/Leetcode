'''
给你两个字符串 haystack 和 needle ，请你在 haystack 字符串中找出 needle 字符串的第一个匹配项的下标（下标从 0 开始）。如果 needle 不是 haystack 的一部分，则返回  -1 。

示例 1：

输入：haystack = "sadbutsad", needle = "sad"
输出：0
解释："sad" 在下标 0 和 6 处匹配。
第一个匹配项的下标是 0 ，所以返回 0 。
示例 2：

输入：haystack = "leetcode", needle = "leeto"
输出：-1
解释："leeto" 没有在 "leetcode" 中出现，所以返回 -1 。
 

提示：

1 <= haystack.length, needle.length <= 104
haystack 和 needle 仅由小写英文字符组成
'''


# 去除空格-反转列表-翻转单词
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        nxt = self.getNext(needle)
        # i 指向文本串
        # j 指向模式串
        j = 0
        for i in range(len(haystack)):
            while(j > 0 and haystack[i] != needle[j]):
                # j指向next的前一个，也就是next j-1
                j = nxt[j-1]
            # 文本和模式串的字符匹配，就i j 一起++
            if(haystack[i] == needle[j]):
                j+=1

            if j == len(needle):
                return i - len(needle) + 1
            
        return -1

    # 构造不减0的前缀表
    def getNext(self, s: str) -> list[int]:
        n = len(s)
        nxt = [0] * n

        # j = nxt[i-1] —— s[0:i] 的最长等长前后缀长度 == j
        # s[0:j] == s[i-j:i]
        j = 0 
        # i 新加入的字符下标 
        for i in range(1, n):
            # 新的i下si！=sj，
            # j回退到上一个满足[0:j_pre] == s[i-j_pre: i], 也就是nex[j-1] j_pre = j - 1
            while j > 0 and s[i] != s[j]:
                j = nxt[j-1]

            # si = sj，新的前后缀在原来j = nxt[i-1]基础上添加了一致的字母，直接新的等长前后缀长度就是原来的j+1
            if s[j]== s[i]:
                j += 1

            # 找到了s[0:j] = s[i+1-j, i+1]
            nxt[i] = j
            
        return nxt

if __name__ == "__main__":
    solution = Solution()
    haystack = "sadbutsad"
    needle = "sad"
    s = "aabaaf"
    list_next = solution.getNext(s)
    res = solution.strStr(haystack, needle)

    pass