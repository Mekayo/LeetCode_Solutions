class Solution(object):
    def majorityElement(self, nums):
        mp={}
        n=len(nums)
        for num in nums:
            mp[num]=mp.get(num,0)+1
        
        for it in mp:
            if mp[it] > n//2:
                return it
            
        