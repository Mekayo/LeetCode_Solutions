class Solution(object):
    def removeDuplicates(self, nums):
        cnt_mp={}
        k=0

        for num in nums:
            cnt_mp[num]=cnt_mp.get(num,0)+1
            if cnt_mp[num] <= 2:
                nums[k]=num
                k+=1
        return k


        