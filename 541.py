'''
给定一个字符串 s 和一个整数 k，从字符串开头算起，每计数至 2k 个字符，就反转这 2k 字符中的前 k 个字符，再重新计数。

如果剩余字符少于 k 个，则将剩余字符全部反转。
如果剩余字符小于 2k 但大于或等于 k 个，则反转前 k 个字符，其余字符保持原样。
 

示例 1：

输入：s = "abcdefg", k = 2
输出："bacdfeg"
示例 2：

输入：s = "abcd", k = 2
输出："bacd"
 

提示：

1 <= s.length <= 104
s 仅由小写英文组成
1 <= k <= 104
'''

class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        s = list(s)
        length = len(s)
        left = 0
        right = 0

        if length < k:
            # 如果剩余字符少于 k 个，则将剩余字符全部反转。
            self.reverse(s, left, length-1)
            return "".join(map(str, s))

        if length >= k and length < 2*k:
            # 如果剩余字符小于 2k 但大于或等于 k 个，则反转前 k 个字符，其余字符保持原样。
            self.reverse(s, left, left+k-1)
            return "".join(map(str, s))

        for i in range(0, length, 2*k):
            left = i
            right = i+k-1
            if right >= length:
                right = length - 1
                s[left:right+1] = self.reverse(s[left:right+1], left-i, right-i)
                break
            s[left:right+1] = self.reverse(s[left:right+1], left-i, right-i)
            

        return "".join(map(str, s))

    def reverse(self, s: list[str], left: int, right: int) -> list[str]:
        while(left < right):
            t = s[left]
            s[left] = s[right]
            s[right] = t
            left += 1
            right -= 1
        return s

if __name__ == "__main__":
    solution: Solution = Solution()
    s: str = "abcdefg"
    # s: str = "abcd"
    # s: str = "a"
    k = 8
    res = solution.reverseStr(s, k)
    pass
