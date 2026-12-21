class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        Map=dict()
        st=[]

        for num in reversed(nums2):
            while st and st[-1]<=num:
                st.pop()
            Map[num]=-1 if not st else st[-1]

            st.append(num)
        
        return [Map[num] for num in nums1]