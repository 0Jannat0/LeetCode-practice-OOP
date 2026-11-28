# 45. Jump Game II

# You are given a 0-indexed array of integers nums of length n. You are initially positioned at index 0.
# Each element nums[i] represents the maximum length of a forward jump from index i. In other words, if you are at index i, you can jump to any index (i + j) where:
# 0 <= j <= nums[i] and
# i + j < n
# Return the minimum number of jumps to reach index n - 1. The test cases are generated such that you can reach index n - 1.

# Solution:

class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        cur_end = 0      # граница, до которой можно дойти текущим числом прыжков
        farthest = 0     # самая дальняя позиция, достижимая ещё одним прыжком

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == cur_end:
                jumps += 1
                cur_end = farthest
                if cur_end >= len(nums) - 1:
                    break

        return jumps