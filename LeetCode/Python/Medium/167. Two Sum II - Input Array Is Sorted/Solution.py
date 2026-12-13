class Solution(object):
    def twoSum(self, numbers, target):
        l, r = 0, len(numbers)-1

        while l < r:
            num = numbers[l]+numbers[r]

            if num == target:
                return [l+1, r+1]
            elif num < target:
                l += 1
            else:
                r-=1