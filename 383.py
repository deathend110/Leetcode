# 给你两个字符串：ransomNote 和 magazine ，判断 ransomNote 能不能由 magazine 里面的字符构成。

# 如果可以，返回 true ；否则返回 false 。

# magazine 中的每个字符只能在 ransomNote 中使用一次。

# 1 <= ransomNote.length, magazine.length <= 105
# ransomNote 和 magazine 由小写英文字母组成


# 翻译一下就是找子串但是不限制顺序。因为一个字母只能用一次
# 哈希表存一下出场字符的顺序即可。

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransomNote_d = dict()
        for s in ransomNote:
            ransomNote_d[s] = ransomNote_d.get(s, 0) + 1
        magazine_d = dict()
        for s in magazine:
            magazine_d[s] = magazine_d.get(s, 0) + 1

        count = 0
        ans = len(ransomNote_d)
        for key in ransomNote_d:
            print(key)
            if key in magazine_d and magazine_d[key] >= ransomNote_d[key]:
                count += 1

        if count == ans:
            return True
         
        return False


if __name__ == "__main__":
    s = Solution()
    ransomNote: str = "bg"
    magazine: str = "efjbdfbdgfjhhaiigfhbaejahgfbbgbjagbddfgdiaigdadhcfcj"
    s.canConstruct(ransomNote, magazine)
    pass