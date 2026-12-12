class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        HighestAmount = 0

        while left < right:

            width = right - left
            MaxHeight = min(heights[left],heights[right]) # max height
            HighestAmount = (MaxHeight * width) if HighestAmount < (MaxHeight * width) else HighestAmount

            if heights[left] > heights[right]:
                right -= 1
            else:
                left +=1
            

        return HighestAmount
        
        



        