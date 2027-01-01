class Solution(object):
    def moveZeroes(self, nums):
        l , r = 0, len(nums)-1

        for r in range (len(nums)):
            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1