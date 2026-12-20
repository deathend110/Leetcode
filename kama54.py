'''
题目描述
给定一个字符串 s，它包含小写字母和数字字符，请编写一个函数，将字符串中的字母字符保持不变，而将每个数字字符替换为number。

例如，对于输入字符串 "a1b2c3"，函数应该将其转换为 "anumberbnumbercnumber"。

输入描述
输入一个字符串 s,s 仅包含小写字母和数字字符。

输出描述
打印一个新的字符串，其中每个数字字符都被替换为了number

输入示例
a1b2c3
输出示例
anumberbnumbercnumber
提示信息
数据范围：
1 <= s.length < 10000。
'''

# s = input()
s = "a1b2c3"
s = "a1b22c"
# s = "3"
# s = "a"
s = list(s)
length_origin = len(s)

# 统计数字
count = 0
for c in s:
    if ord('0') <= ord(c) <= ord('9'):
        count += 1

# 扩容list
s.extend([''] * count * 5)
length_resize = len(s)

# double point
i = length_origin-1
j = length_resize -1
while i >= 0:
    if  ord('0') <= ord(s[i]) <= ord('9'):
        s[j] = 'r'; j-=1
        s[j] = 'e'; j-=1
        s[j] = 'b'; j-=1
        s[j] = 'm'; j-=1
        s[j] = 'u'; j-=1
        s[j] = 'n'; j-=1
    else:
        s[j] = s[i]; j-=1
    i -= 1
s = "".join(map(str, s))
print(s)
pass
