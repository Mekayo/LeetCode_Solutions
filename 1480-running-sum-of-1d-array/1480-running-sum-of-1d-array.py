class Solution(object):
    def runningSum(self, nums):
        prefix_sum=nums[0]

        for i in range(1,len(nums)):
            prefix_sum+=nums[i]
            nums[i]=prefix_sum
        return nums
        