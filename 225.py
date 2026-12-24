'''
请你仅使用两个队列实现一个后入先出（LIFO）的栈，并支持普通栈的全部四种操作（push、top、pop 和 empty）。

实现 MyStack 类：

void push(int x) 将元素 x 压入栈顶。
int pop() 移除并返回栈顶元素。
int top() 返回栈顶元素。
boolean empty() 如果栈是空的，返回 true ；否则，返回 false 。
 

注意：

你只能使用队列的标准操作 —— 也就是 push to back、peek/pop from front、size 和 is empty 这些操作。
你所使用的语言也许不支持队列。 你可以使用 list （列表）或者 deque（双端队列）来模拟一个队列 , 只要是标准的队列操作即可。
 

示例：

输入：
["MyStack", "push", "push", "top", "pop", "empty"]
[[], [1], [2], [], [], []]
输出：
[null, null, null, 2, 2, false]

解释：
MyStack myStack = new MyStack();
myStack.push(1);
myStack.push(2);
myStack.top(); // 返回 2
myStack.pop(); // 返回 2
myStack.empty(); // 返回 False
 

提示：

1 <= x <= 9
最多调用100 次 push、pop、top 和 empty
每次调用 pop 和 top 都保证栈不为空
 

进阶：你能否仅用一个队列来实现栈。
'''

class MyStack:
    '''
    队列实现栈，仅使用：push to back、peek/pop from front、size 和 is empty
    '''
    def __init__(self):
        self.queue: list[int] = []
        return

    def push(self, x: int) -> None:
        '''
        stack push to top
        '''
        self.queue.append(x)
        
    def pop(self) -> int:
        '''
        移除并返回栈顶元素。
        '''
        # 想弹出模拟stack顶的元素，就是弹出queue最新添加的元素
        # 我们把当前queue的前n-1个元素重新push回去，这样整体顺序不变，只不过把stack最顶部的元素移动到了queue的最前端，直接pop即可
        length = len(self.queue)
        for i in range(length-1):
            t = self.queue.pop(0)
            self.queue.append(t)

        return self.queue.pop(0)

    def top(self) -> int:
        '''
        返回栈顶元素。
        '''
        res = self.pop()
        self.push(res)
        return res

    def empty(self) -> bool:
        '''
        如果栈是空的，返回 true ；否则，返回 false 。
        '''
        if len(self.queue) == 0: return True
        return False

if __name__ == "__main__":
    obj = MyStack()
    obj.push(1)
    obj.push(2)
    param_3 = obj.top()
    param_2 = obj.pop()
    param_4 = obj.empty()
    pass
