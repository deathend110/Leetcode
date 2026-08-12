
from typing import List


# 给你四个整数数组 nums1、nums2、nums3 和 nums4 ，数组长度都是 n ，请你计算有多少个元组 (i, j, k, l) 能满足：
# 0 <= i, j, k, l < n
# nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0

# 每个数组取一个数字，相加得0 共有多少种组合 返回组合数
class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        d = dict()
        length = len(nums1)
        for i in range(length):
            for j in range(length):
                key = nums1[i] + nums2[j]
                d[key] = d.get(key, 0) + 1
        count: int = 0
        for i in range(length):
            for j in range(length):
                dis = 0 - (nums3[i] + nums4[j])
                if dis in d:
                    count += d.get(dis)
        
        return count

    
if __name__ == "__main__":
    solution = Solution()
    nums1 = [1,2]
    nums2 = [-2,-1]
    nums3 = [-1,2]
    nums4 = [0,2]
    res = solution.fourSumCount(nums1, nums2, nums3, nums4)
    pass