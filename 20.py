'''
20. 有效的括号
简单
相关标签
premium lock icon
相关企业
提示
给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s ，判断字符串是否有效。

有效字符串需满足：

左括号必须用相同类型的右括号闭合。
左括号必须以正确的顺序闭合。
每个右括号都有一个对应的相同类型的左括号。
 

示例 1：

输入：s = "()"

输出：true

示例 2：

输入：s = "()[]{}"

输出：true

示例 3：

输入：s = "(]"

输出：false

示例 4：

输入：s = "([])"

输出：true

示例 5：

输入：s = "([)]"

输出：false

 

提示：

1 <= s.length <= 104
s 仅由括号 '()[]{}' 组成
'''


class Solution:
    def isValid(self, s: str) -> bool:
        # 先求长度 若非偶数直接滚
        s = list(s)
        if len(s) % 2 != 0: return False

        stack = []

        is_push: bool = False
        
        for c in s:
            # 左括号入栈
            if c == '(': stack.append(')'); is_push=True; continue
            if c == '[': stack.append(']'); is_push=True; continue
            if c == '{': stack.append('}'); is_push=True; continue

            # 右括号判断
            if c == ')':
                if len(stack) == 0:
                    return False
                if stack.pop() != c : 
                    return False
                continue
            if c == ']':
                if len(stack) == 0:
                    return False
                if stack.pop() != c : 
                    return False
                continue
            if c == '}':
                if len(stack) == 0:
                    return False
                if stack.pop() != c : 
                    return False
                continue

        # 遍历完s stack还有值
        if len(stack) != 0: return False
        
        return True


if __name__ == "__main__":
    s = "([)]"
    s = "()"
    s = str("()[]{}")
    # s = "(]"
    # s = "([])"
    # s = "([])))"
    S = Solution()
    r = S.isValid(s)
    pass