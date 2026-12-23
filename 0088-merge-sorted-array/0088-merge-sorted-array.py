class Solution(object):
    def merge(self, nums1, m, nums2, n):
         
        for num in nums2:
            nums1[m]=num
            m+=1
        nums1.sort()