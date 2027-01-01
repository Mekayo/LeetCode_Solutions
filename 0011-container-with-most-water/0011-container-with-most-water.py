class Solution(object):
    def maxArea(self, height):
        l,r=0,len(height)-1
        max_area=0
        area=1
        while l < r:
            length=min(height[l],height[r])
            breadth=r-l
            area=length*breadth

            max_area=max(area,max_area)
            if height[l] <height[r]:
                l+=1
            else :r-=1
        return max_area



        