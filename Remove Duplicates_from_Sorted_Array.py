class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums = [1, 2, 3, 3, 4, 5, 5]

if len(nums) == 0:
    print(0)
else:
    k = 1

    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            nums[k] = nums[i]
            k += 1

    print(nums)
    print(k)