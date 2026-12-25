'''
给出由小写字母组成的字符串 s，重复项删除操作 会选择两个相邻且相同的字母，并删除它们。

在 s 上反复执行重复项删除操作，直到无法继续删除。

在完成所有重复项删除操作后返回最终的字符串。答案保证唯一。

 

示例 1：

输入："abbaca"
输出："ca"
解释：
例如，在 "abbaca" 中，我们可以删除 "bb" 由于两字母相邻且相同，这是此时唯一可以执行删除操作的重复项。之后我们得到字符串 "aaca"，其中又只有 "aa" 可以执行重复项删除操作，所以最后的字符串为 "ca"。
示例 2：

输入：s = "azxxzy"
输出："ay"
 

提示：

1 <= s.length <= 105
s 仅由小写英文字母组成。
'''

class Solution:
    def removeDuplicates(self, s: str) -> str:
        # 用stack 来存储
        # 当stack.top == s[i] -> pop
        # 当stack.top != s[i] -> push(s[i])
        stack = []
        for c in s:
            if stack  and stack[-1] == c:
                stack.pop()
            else:
                stack.append(c)
        
        return "".join(stack)

if __name__ == "__main__":
    solution = Solution()
    s: str = "abbaca"
    res = solution.removeDuplicates(s)

    pass