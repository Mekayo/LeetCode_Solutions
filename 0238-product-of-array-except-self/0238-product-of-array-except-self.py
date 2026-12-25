class Solution(object):
    def productExceptSelf(self, nums):
        n=len(nums)
        ans=[1]*n
        i=1
        while i<n:
            ans[i]=nums[i-1] * ans[i-1]
            i+=1
        back=1
        for j in range(n-1,-1,-1):
            ans[j]*=back
            back*=nums[j]
        return ans        