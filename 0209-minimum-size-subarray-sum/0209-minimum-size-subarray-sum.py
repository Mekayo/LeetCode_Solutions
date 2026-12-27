class Solution(object):
    def minSubArrayLen(self, target, nums):
        
        min_length=1e9
        L=0
        Sum=0
        for R in range(len(nums)):
            Sum+=nums[R]
            while R < len(nums) and Sum>=target :
                min_length=min(min_length, R-L+1)
                Sum=Sum-nums[L]
                L+=1
            
        
        return min_length if min_length<=len(nums) else 0  
