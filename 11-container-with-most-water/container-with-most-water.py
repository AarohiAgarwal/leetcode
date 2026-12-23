class Solution:
    def maxArea(self, height: List[int]) -> int:
        n=len(height)
        start=0
        end=n-1
        maxarea=0
        while start<end:
            width=end-start
            area= width * min(height[start], height[end])
            maxarea=max(maxarea,area)

            if height[start]<height[end]:
                start+=1
            else:
                end-=1
        return maxarea
        