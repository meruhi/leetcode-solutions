class Solution:
    def twoSum(self, nums, target):
        # Create a dictionary to store the indices of numbers
        num_to_index = {}

        # Iterate through the array
        for i, num in enumerate(nums):
            # Calculate the complement needed to reach the target
            complement = target - num

            # Check if the complement exists in the dictionary
            if complement in num_to_index:
                return [num_to_index[complement], i]

            # Store the number's index in the dictionary
            num_to_index[num] = i

# Example usage:
s = Solution()
nums1 = [2, 7, 11, 15]
target1 = 9
print(s.twoSum(nums1, target1))  # Output: [0, 1]

nums2 = [3, 2, 4]
target2 = 6
print(s.twoSum(nums2, target2))  # Output: [1, 2]

nums3 = [3, 3]
target3 = 6
print(s.twoSum(nums3, target3))  # Output: [0, 1]