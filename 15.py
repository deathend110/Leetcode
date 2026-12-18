# 给你一个整数数组 nums ，判断是否存在三元组 [nums[i], nums[j], nums[k]] 
# 满足 i != j、i != k 且 j != k ，同时还满足 nums[i] + nums[j] + nums[k] == 0 。请你返回所有和为 0 且不重复的三元组。

# 注意：答案中不可以包含重复的三元组。
# 3 <= nums.length <= 3000
# -105 <= nums[i] <= 105

# hash

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums = sorted(nums)

        length = len(nums)
        res = []

        for i in range(length):
            # 去重判断
            if(i>0 and nums[i] == nums[i - 1]):
                continue

            left = i + 1
            right = length - 1

            while(left < right):
                temp_sum = nums[i] + nums[left] + nums[right]
                
                # 判断是否sum为0
                if(temp_sum == 0):
                    # yes
                    temp = [nums[i] , nums[left] , nums[right]]
                    res.append(temp)
                    while(left < right and nums[left + 1] == nums[left]): left = left - 1 # 去重left
                    while(left < right and nums[right - 1] == nums[right]): right = right - 1 # 去重right
                    right = right - 1
                    left = left + 1
                    
                elif(temp_sum > 0):
                    right = right - 1
                else:
                    left = left + 1

        return res


if __name__ == "__main__":
    s: Solution = Solution()
    nums: list = [1,2,0,1,0,0,0,0]
    res = s.threeSum(nums)
    pass
