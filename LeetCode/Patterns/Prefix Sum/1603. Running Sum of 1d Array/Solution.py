class Solution(object):
    
    def runningSum(self, nums):
        output = []
        sum = 0
        for i in range(len(nums)):
            sum += nums[i]
            output.append(sum)
        return output
        