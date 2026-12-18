# 给你一个由 n 个整数组成的数组 nums ，和一个目标值 target 。请你找出并返回满足下述全部条件且不重复的四元组 [nums[a], nums[b], nums[c], nums[d]] （若两个四元组元素一一对应，则认为两个四元组重复）：

# 0 <= a, b, c, d < n
# a、b、c 和 d 互不相同
# nums[a] + nums[b] + nums[c] + nums[d] == target
# 你可以按 任意顺序 返回答案 。

 

# 示例 1：

# 输入：nums = [1,0,-1,0,-2,2], target = 0
# 输出：[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]
# 示例 2：

# 输入：nums = [2,2,2,2,2], target = 8
# 输出：[[2,2,2,2]]
 

# 提示：

# 1 <= nums.length <= 200
# -109 <= nums[i] <= 109
# -109 <= target <= 109

class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums = sorted(nums)
        length = len(nums)
        res = []

        for i in range(length):
            for j in range(i+1, length):
                left = j + 1
                right = length - 1

                if(i > 0 and nums[i] == nums[i-1]): continue
                if(j > i+1 and nums[j] == nums[j-1]): continue

                while(left < right):
                    tempSum = nums[i] + nums[j] + nums[left] + nums[right]

                    if(tempSum == target):
                        temp = [nums[i] , nums[j] , nums[left] , nums[right]]
                        res.append(temp)
                        while(left < right and nums[left] == nums[left+1]) : left += 1
                        while(left < right and nums[right] == nums[right-1]) : right -= 1
                        left += 1
                        right -= 1
                    elif(tempSum < target):
                        left += 1
                    else:
                        right -= 1
                pass
        return


if __name__ == "__main__":
    s: Solution = Solution()
    nums: list = [2,2,2,2,2]
    target = 8
    res = s.fourSum(nums, target)
    pass
