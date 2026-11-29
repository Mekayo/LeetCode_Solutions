class Solution(object):
    def canJump(self, nums):
        n=len(nums)
        leng=n-1
        for i in range(n-1,-1,-1):
            if (i + nums[i]) >=leng:
                leng=i
        return leng==0  
        