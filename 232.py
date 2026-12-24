'''
请你仅使用两个栈实现先入先出队列。队列应当支持一般队列支持的所有操作（push、pop、peek、empty）：

实现 MyQueue 类：

void push(int x) 将元素 x 推到队列的末尾
int pop() 从队列的开头移除并返回元素
int peek() 返回队列开头的元素
boolean empty() 如果队列为空，返回 true ；否则，返回 false
说明：

你 只能 使用标准的栈操作 —— 也就是只有 push to top, peek/pop from top, size, 和 is empty 操作是合法的。
你所使用的语言也许不支持栈。你可以使用 list 或者 deque（双端队列）来模拟一个栈，只要是标准的栈操作即可。
 

示例 1：

输入：
["MyQueue", "push", "push", "peek", "pop", "empty"]
[[], [1], [2], [], [], []]
输出：
[null, null, null, 1, 1, false]

解释：
MyQueue myQueue = new MyQueue();
myQueue.push(1); // queue is: [1]
myQueue.push(2); // queue is: [1, 2] (leftmost is front of the queue)
myQueue.peek(); // return 1
myQueue.pop(); // return 1, queue is [2]
myQueue.empty(); // return false
 

提示：

1 <= x <= 9
最多调用 100 次 push、pop、peek 和 empty
假设所有操作都是有效的 （例如，一个空的队列不会调用 pop 或者 peek 操作）
'''


class MyQueue:
    '''
    队列实现：先进先出，后进后出
    '''
    def __init__(self):
        '''
        使用两个stack来实现队列
        一个stack in，所有入队列的元素进入stack in
        一个stack out，所有出队列的元素从stack out 出
        '''
        self.stack_in: list[int] = []
        self.stack_out: list[int] = []

    
    def push(self, x: int) -> None:
        '''
        往队列中push一个元素
        '''
        if isinstance(x, int):
            # 实现：往stack in push一个元素
            self.stack_in.append(x)
        

    def pop(self) -> int:
        '''
        返回并移除队列开头的元素
        '''
        # 这个复杂一点。
        # 因为弹出元素是从stack out中弹出的，而stack out的元素来自stack in
        
        if len(self.stack_out) != 0:
            # 若pop时 stack out中有元素，直接pop
            return self.stack_out.pop()
        else:    
            # 若stack out没有元素, 需要把stack in的元素全部给stack out
            # 由于stack 先进后出的特性，in out stack这样操作后会自动形成一个先进先出的形式
            while len(self.stack_in) != 0:
                self.stack_out.append(self.stack_in.pop())

            return self.stack_out.pop()
            
        

    def peek(self) -> int:
        '''
        返回队列开头元素的值 （不移除）
        '''
        res = self.pop()
        # 给stack out补回去
        self.stack_out.append(res)
        return res

    def empty(self) -> bool:
        '''
        如果队列为空，返回 true ；否则，返回 false
        '''
        if len(self.stack_out) == 0 and len(self.stack_in) == 0: return True
        return False



if __name__ == "__main__":
    obj = MyQueue()
    obj.push(1)
    obj.push(2)
    param_3 = obj.peek()
    param_2 = obj.pop()
    param_4 = obj.empty()    
    pass
