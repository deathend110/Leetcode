'''
给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到数组的最右侧。你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。

返回 滑动窗口中的最大值 。

示例 1：

输入：nums = [1,3,-1,-3,5,3,6,7], k = 3
输出：[3,3,5,5,6,7]
解释：
滑动窗口的位置                最大值
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7
示例 2：

输入：nums = [1], k = 1
输出：[1]
 

提示：

1 <= nums.length <= 105
-104 <= nums[i] <= 104
1 <= k <= nums.length
'''
class singleQueue:
    '''
    单调队列 只维护当前窗口下可能成为max值的元素 队列本身单调减
    pop（value） 当窗口移除的元素 value 等于队列最大值时 pop 该 value ；否则什么都不做
    push（value） 当窗口加入的元素 value 大于队列入口元素值时，弹出队列入口元素值，直到 push value 小于队列入口的元素值
    front 返回队列开头元素，也是当前窗口最大值
    '''
    def __init__(self):
        self.__queue: list[int] = []
        return
    
    def pop(self, value: int) -> None:
        '''value 是当前循环下，windows移除的元素'''
        if value == self.front():
            self.__queue.pop(0) # 弹出首位元素，也就是最大value
        return
    
    def push(self, value: int) -> None:
        '''value 是当前循环下，进入窗口的元素'''
        while self.__queue and value > self.__queue[-1]: # 当入队元素大于队列入口元素值时，让小于 value 的队列值滚
            self.__queue.pop()
        self.__queue.append(value)
        return

    def front(self) -> int:
        return self.__queue[0]

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        res: list[int] = []
        left = 0
        right = 0
        queue: singleQueue = singleQueue()

        # 第0个窗口
        while right < k:
            queue.push(nums[right])
            right += 1
        res.append(queue.front())

        # i代表第i个窗口
        for i in range(1, len(nums) - k + 1):
            queue.push(nums[right])
            queue.pop(nums[i-1])
            res.append(queue.front())
            right += 1
            
        return res



if __name__ == "__main__":
    solution = Solution()
    nums: list[str] = [1,3,-1,-3,5,3,6,7]
    k: int = 3
    res = solution.maxSlidingWindow(nums=nums, k=k)

    pass