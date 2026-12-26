'''
给你一个字符串数组 tokens ，表示一个根据 逆波兰表示法 表示的算术表达式。

请你计算该表达式。返回一个表示表达式值的整数。

注意：

有效的算符为 '+'、'-'、'*' 和 '/' 。
每个操作数（运算对象）都可以是一个整数或者另一个表达式。
两个整数之间的除法总是 向零截断 。
表达式中不含除零运算。
输入是一个根据逆波兰表示法表示的算术表达式。
答案及所有中间计算结果可以用 32 位 整数表示。
'''

class Solution:

  def evalRPN(self, tokens: list[str]) -> int:
    # 逆波兰表达式是一个后缀表达式
    # 比如正常算术式，也是中缀表达式：(3 + 4) * 5
    # 用 RPN 就是：3 4 + 5 *
    # 对于二元运算符，就是 num_left, num_right, op
    stack: list[int] = []
    handlers = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        # 注意 int 除法向零截断（与 Python // 向下取整不同）
        "/": lambda a, b: int(a / b),
    }

    for token in tokens:
      if token in handlers:
        # 运算符：先 pop 出的是右操作数，后 pop 出的是左操作数
        num_right = stack.pop()
        num_left = stack.pop()
        # 计算结果压回栈中
        stack.append(handlers[token](num_left, num_right))
      else:
        # 数字（含负数字符串）：直接转为 int 入栈
        stack.append(int(token))

    # 扫描结束后，栈顶唯一元素即为最终结果
    return stack.pop()



if __name__ == "__main__":
    solution = Solution()
    s: list[str] = ["2","1","+","3","*"]
    s: list[str] = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
    res = solution.evalRPN(s)

    pass