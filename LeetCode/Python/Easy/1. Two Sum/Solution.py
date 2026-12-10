class Solution(object):
    def twoSum(self, nums, target):
        nums.sort()
        l, r = 0, len(nums) - 1

        while l < r:
            total = nums[l] + nums[r]

            if total == target:
                return [l, r]
            elif total > target:
                l += 1
            else:
                r -= 1
        return []