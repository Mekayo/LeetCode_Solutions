class Solution(object):
    def majorityElement(self, nums):
        
        ans=[]
        count=Counter(nums)
        n=len(nums)
        st=set(nums)
        for num in st:
            if count[num]>(n/3):
                ans.append(num)
        
        return ans