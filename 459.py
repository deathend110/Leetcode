'''
给定一个非空的字符串 s ，检查是否可以通过由它的一个子串重复多次构成。

示例 1:

输入: s = "abab"
输出: true
解释: 可由子串 "ab" 重复两次构成。
示例 2:

输入: s = "aba"
输出: false
示例 3:

输入: s = "abcabcabcabc"
输出: true
解释: 可由子串 "abc" 重复四次构成。 (或子串 "abcabc" 重复两次构成。)
 

提示：

1 <= s.length <= 104
s 由小写英文字母组成
'''


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        # s本身前后重叠，去除首尾后在S+S中间能发现S说明S是可以由其子串重复构成
        s_new = list(s + s)
        s_new.pop(0)
        s_new.pop(-1)
        s_new = "".join(s_new)
        if s_new.find(s) != -1:
            return True
        
        return False

    def getNext(self, s: str) -> list[int]:
        length = len(s)
        nxt = [0 for _ in range(length)]
        # j代表当前子串的最长相等前后缀的长度
        j = 0 
        # 开始默认满足：nxt[i-1] = j 即 s[0:j] = s[i-j:i]
        # 循环求: nxt[i] ?= j+1
        for i in range(1, length): # i 得从1开始，因为i=0没有前后缀
            # 若s[i] != s[j] 说明现在的新最长前后缀得在nxt[i-1] = j的基础上回退，也就是j = nxt[j-1]： 
            while(j > 0 and s[i] != s[j]):
                j = nxt[j-1]

            # 若s[i] == s[j] 那么nxt[i] ?= j+1 成立
            if s[i] == s[j]:
                j+=1 
            
            nxt[i] = j

        return nxt



if __name__ == "__main__":
    solution = Solution()
    s = "abab"
    list_next = solution.getNext(s)
    res = solution.repeatedSubstringPattern(s)

    pass